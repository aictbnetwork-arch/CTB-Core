"""Indexed SQLite UTXO ledger, isolated from prior RC2 databases.
All block mutations atomic. Only referenced inputs and recent difficulty window read.
No public-production readiness claim; reorg and independent audit still required.
"""
import os, sqlite3, time, hashlib
from pathlib import Path
from contextlib import contextmanager
import consensus as c
import node, tx, network, asset_tx
from cryptography.exceptions import InvalidSignature

class Store:
    def __init__(self,path):
        self.path=Path(path).resolve()
        if not self.path.parent.is_dir():raise ValueError('create private database directory first')
        fd=os.open(self.path,os.O_CREAT|os.O_RDWR,0o600);os.close(fd)
        with self.connection(True) as db:
            for sql in (
                'CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY,value TEXT NOT NULL)',
                'CREATE TABLE IF NOT EXISTS blocks (height INTEGER PRIMARY KEY,body BLOB NOT NULL)',
                'CREATE TABLE IF NOT EXISTS undo (height INTEGER PRIMARY KEY, body BLOB NOT NULL)',
                'CREATE TABLE IF NOT EXISTS pool (position INTEGER PRIMARY KEY,body BLOB NOT NULL)',
                'CREATE TABLE IF NOT EXISTS utxo (tid TEXT NOT NULL,idx INTEGER NOT NULL,owner TEXT NOT NULL,amount INTEGER NOT NULL,maturity INTEGER NOT NULL,PRIMARY KEY(tid,idx)) WITHOUT ROWID',
                'CREATE INDEX IF NOT EXISTS utxo_owner ON utxo(owner)',
                'CREATE TABLE IF NOT EXISTS seen (tid TEXT PRIMARY KEY) WITHOUT ROWID',
                'CREATE TABLE IF NOT EXISTS rate (bucket TEXT NOT NULL,minute INTEGER NOT NULL,n INTEGER NOT NULL,PRIMARY KEY(bucket,minute)) WITHOUT ROWID'):
                db.execute(sql)
            if 'asset' not in {r[1] for r in db.execute('PRAGMA table_info(utxo)')}:
                db.execute("ALTER TABLE utxo ADD COLUMN asset TEXT NOT NULL DEFAULT 'CTB'")
            db.execute('CREATE INDEX IF NOT EXISTS utxo_owner_asset ON utxo(owner,asset)')
            info=dict(db.execute('SELECT key,value FROM meta'))
            if not info:
                if db.execute('SELECT COUNT(*) FROM blocks').fetchone()[0]:raise ValueError('unidentified database')
                db.executemany('INSERT INTO meta VALUES (?,?)', [('genesis',c.GENESIS_HASH),('schema','indexed-v1'),('height','0'),('tip',c.GENESIS_HASH),('issued','0'),('work','0')])
                db.execute('INSERT INTO blocks VALUES (0,?)',(c.canonical(c.GENESIS),))
            elif info.get('genesis')!=c.GENESIS_HASH or info.get('schema')!='indexed-v1':raise ValueError('use separate indexed database; old ledger not migrated')
    @contextmanager
    def connection(self,write=False):
        db=sqlite3.connect(self.path,timeout=4,isolation_level=None)
        try:
            db.execute('PRAGMA trusted_schema=OFF');db.execute('PRAGMA busy_timeout=4000');db.execute('PRAGMA synchronous=FULL')
            db.execute('BEGIN IMMEDIATE' if write else 'BEGIN');yield db;db.commit()
        except BaseException:db.rollback();raise
        finally:db.close()
    def meta(self,db):
        x=dict(db.execute('SELECT key,value FROM meta'));return int(x['height']),x['tip'],int(x['issued']),int(x['work'])
    def window(self,db,h):
        rows=db.execute('SELECT height,body FROM blocks WHERE height>=? AND height<=? ORDER BY height',(max(0,h-10),h)).fetchall()
        if [r[0] for r in rows]!=list(range(max(0,h-10),h+1)):raise ValueError('missing header')
        return [node.decode(r[1]) for r in rows]
    def target(self,window,h):
        return c.target_for_window(window,h+1)
    def status(self,db):
        h,tip,issued,work=self.meta(db);target=self.target(self.window(db,h),h)
        return dict(network=c.NETWORK,mainnet=h>network.CHECKPOINT_HEIGHT,checkpoint=network.CHECKPOINT,genesis=c.GENESIS_HASH,height=h,tip=tip,chainwork=str(work),target=f'{target:064x}',issued_units=issued,locked_reserve_units=c.PIONEER_RESERVE,max_supply_units=c.MAX_SUPPLY)
    def health(self):
        with self.connection() as db:return self.status(db)
    def page(self,start,limit):
        with self.connection() as db:
            rows=db.execute('SELECT body FROM blocks WHERE height>=? ORDER BY height LIMIT ?',(start,limit)).fetchall()
            return {'start':start,'blocks':[node.decode(x[0]) for x in rows]}
    def balance(self,owner):
        tx.hexbytes(owner,32)
        with self.connection() as db:
            h=self.meta(db)[0]+1
            # API response bounded by pagination; totals remain complete.
            rows=db.execute('SELECT tid,idx,amount,maturity FROM utxo WHERE owner=? AND asset=? ORDER BY tid,idx LIMIT 1001',(owner,'CTB')).fetchall()
            total,spendable=db.execute('SELECT COALESCE(SUM(amount),0),COALESCE(SUM(CASE WHEN maturity<=? THEN amount ELSE 0 END),0) FROM utxo WHERE owner=? AND asset=?',(h,owner,'CTB')).fetchone()
            return dict(owner=owner,next_height=h,outputs=[dict(txid=t,index=i,amount=a,spendable_at=m) for t,i,a,m in rows[:1000]],outputs_truncated=len(rows)>1000,spendable=spendable,total=total)
    def assets(self,owner):
        tx.hexbytes(owner,32)
        with self.connection() as db:
            h=self.meta(db)[0]+1
            balances={a:{'total':0,'spendable':0} for a in sorted(asset_tx.ASSETS)}
            for a,t,v in db.execute('SELECT asset,SUM(amount),SUM(CASE WHEN maturity<=? THEN amount ELSE 0 END) FROM utxo WHERE owner=? GROUP BY asset',(h,owner)):
                balances[a]={'total':t,'spendable':v}
            return {'owner':owner,'next_height':h,'active':asset_tx.active(h),'assets':balances}
    def asset_outputs(self,owner):
        tx.hexbytes(owner,32)
        with self.connection() as db:
            h,tip,_,_=self.meta(db)
            rows=db.execute('SELECT tid,idx,asset,amount,maturity FROM utxo WHERE owner=? ORDER BY tid,idx LIMIT 1001',(owner,)).fetchall()
            return dict(owner=owner,next_height=h+1,tip=tip,outputs=[dict(txid=t,index=i,asset=a,amount=n,spendable_at=m) for t,i,a,n,m in rows[:1000]],truncated=len(rows)>1000,active=asset_tx.active(h+1))
    def orders_page(self,offset=0,limit=100):
        with self.connection() as db:
            h,tip,_,_=self.meta(db);found=[];skipped=0
            if asset_tx.ACTIVATION is None:return dict(tip=tip,orders=[],next_offset=None)
            for height,raw in db.execute('SELECT height,body FROM blocks WHERE height>=? ORDER BY height',(asset_tx.ACTIVATION,)):
                for it in node.decode(raw)['transactions']:
                    body=it['tx']
                    if body.get('version')!=2:continue
                    for i,out in enumerate(body['outputs']):
                        if 'order' not in out:continue
                        tid=asset_tx.ident(body)
                        if not db.execute('SELECT 1 FROM utxo WHERE tid=? AND idx=?',(tid,i)).fetchone():continue
                        if skipped<offset:skipped+=1;continue
                        if len(found)==limit:return dict(tip=tip,orders=found,next_offset=offset+limit)
                        found.append(dict(txid=tid,index=i,height=height,order=out['order']))
            return dict(tip=tip,orders=found,next_offset=None)
    def pool(self,db):return [node.decode(x[0]) for x in db.execute('SELECT body FROM pool ORDER BY position LIMIT ?',(c.MAX_TX,))]
    def apply_items(self,db,items,height):
        """Validate and mutate SQL state within outer transaction or rollback savepoint."""
        if type(items) is not list or len(items)>c.MAX_TX:raise ValueError('bad transaction count')
        fees=0
        for item in items:
            if not isinstance(item,dict) or not isinstance(item.get('tx'),dict):raise ValueError('bad transaction')
            body=item['tx']; multi=body.get('version')==2
            tid=asset_tx.ident(body) if multi else hashlib.sha256(tx.canonical(body,c.tx_domain(height))).hexdigest()
            markers={tid}
            if multi and body['operation']!='transfer':markers.add(asset_tx.proof_id(body))
            seen={x for x in markers if db.execute('SELECT 1 FROM seen WHERE tid=?',(x,)).fetchone()}
            if seen:raise ValueError('repeated transaction or reserve proof')
            u={}; mat={}
            for x in body['inputs']:
                k=(x['txid'],x['index']);r=db.execute('SELECT owner,amount,maturity,asset FROM utxo WHERE tid=? AND idx=?',k).fetchone()
                if not r or height<r[2]:raise ValueError('spent, missing or immature output')
                u[k]={'owner':r[0],'amount':r[1],'asset':r[3]};mat[k]=r[2]
            pool_inventory=None
            if multi and any(x.get('pool') is True for x in body['inputs']):
                assets={u[(x['txid'],x['index'])]['asset'] for x in body['inputs'] if x.get('pool') is True}
                pool_inventory={(t,i) for asset in assets for t,i in db.execute('SELECT tid,idx FROM utxo WHERE owner=? AND asset=?',(asset_tx.pool_rules.OWNER,asset))}
            new,_,newseen,fee=c.apply_tx(item,u,mat,seen,height,pool_inventory)
            for k in u:db.execute('DELETE FROM utxo WHERE tid=? AND idx=?',k)
            for (t,i),v in new.items():db.execute('INSERT INTO utxo(tid,idx,owner,amount,maturity,asset) VALUES (?,?,?,?,0,?)',(t,i,v['owner'],v['amount'],v.get('asset','CTB')))
            for ident in newseen:db.execute('INSERT INTO seen VALUES (?)',(ident,))
            if multi:
                for asset,total in db.execute('SELECT asset,SUM(amount) FROM utxo GROUP BY asset'):
                    if asset!='CTB' and total>asset_tx.LIMIT:raise ValueError('asset supply limit')
            fees+=fee
        return fees
    def trial(self,db,items,h):
        db.execute('SAVEPOINT trial')
        try:return self.apply_items(db,items,h)
        finally:db.execute('ROLLBACK TO trial');db.execute('RELEASE trial')
    def build_template(self,db,owner,items):
        tx.hexbytes(owner,32)
        if owner==c.ZERO:raise ValueError('bad miner')
        h,tip,issued,_=self.meta(db);win=self.window(db,h);h+=1
        if h <= network.CHECKPOINT_HEIGHT:raise ValueError('import historical prefix first')
        fees=self.trial(db,items,h)
        now=int(time.time());stamp=max(now,c.time_floor(win,h))
        if stamp>now+c.future_limit(h):raise ValueError('clock drift')
        b=dict(network=c.NETWORK,height=h,previous=tip,timestamp=stamp,target=f'{self.target(win,h-1):064x}',nonce=0,miner=owner,reward=min(c.block_reward(h),c.MINING_CAP-issued)+fees,transactions=items,reserve=0)
        if len(c.canonical(b))>c.MAX_BLOCK_BYTES:raise ValueError('template too large')
        return b
    def template(self,owner):
        with self.connection() as db:return self.build_template(db,owner,self.pool(db))
    def add_tx(self,item):
        with self.connection(True) as db:
            pool=self.pool(db)
            if len(pool)>=c.MAX_TX:raise ValueError('mempool full')
            self.build_template(db,'01'*32,pool+[item]);db.execute('INSERT INTO pool(body) VALUES (?)',(c.canonical(item),))
            return {'accepted':True,'txid':(asset_tx.ident(item['tx']) if item['tx'].get('version')==2 else hashlib.sha256(tx.canonical(item['tx'])).hexdigest())}
    def submit(self,b):
        with self.connection(True) as db:
            pool=self.pool(db);self._append(db,b);self._repool(db,pool)
            return self.status(db)
    def _append(self,db,b):
        h,tip,issued,work=self.meta(db);win=self.window(db,h);target=self.target(win,h);h+=1
        if type(b) is not dict or set(b)!=set(c.GENESIS) or b['network']!=network.chain_id(h) or type(b['height']) is not int or b['height']!=h or b['previous']!=tip:raise ValueError('bad chain linkage')
        if type(b['reserve']) is not int or b['reserve']!=0 or not c.integer(b['timestamp'],c.time_floor(win,h),int(time.time())+c.future_limit(h)):raise ValueError('bad reserve or timestamp')
        if b['target']!=f'{target:064x}' or not c.integer(b['nonce'],0,2**64-1) or tx.hexbytes(b['miner'],32)==bytes(32):raise ValueError('bad miner, difficulty or nonce')
        raw=c.canonical(b);digest=c.hash_block(b)
        network.check_boundary(h,digest,tip)
        if len(raw)>c.MAX_BLOCK_BYTES or int(digest,16)>target:raise ValueError('bad size or PoW')
        items=b['transactions']
        if type(items) is not list or len(items)>c.MAX_TX:raise ValueError('bad transaction count')
        height=h
        touched=set();ids=[]
        for item in items:
            body=item['tx'];multi=body.get('version')==2;tid=asset_tx.ident(body) if multi else hashlib.sha256(tx.canonical(body,c.tx_domain(height))).hexdigest();ids.append(tid)
            if multi and body['operation']!='transfer':ids.append(asset_tx.proof_id(body))
            touched.update((x['txid'],x['index']) for x in body['inputs'])
            touched.update((tid,i) for i in range(len(body['outputs'])))
        ident=c.coinbase_id(b);ids.append(ident);touched.add((ident,0))
        before=[]
        for t,i in sorted(touched):
            row=db.execute('SELECT owner,amount,maturity,asset FROM utxo WHERE tid=? AND idx=?',(t,i)).fetchone()
            before.append([t,i,list(row) if row else None])
        journal={'previous':[h-1,tip,issued,work],'outputs':before,'seen':ids}
        db.execute('INSERT INTO undo VALUES (?,?)',(h,c.canonical(journal)))
        fees=self.apply_items(db,items,h);allowed=min(c.block_reward(h),c.MINING_CAP-issued)
        if not c.integer(b['reward'],0,c.MAX_SUPPLY) or b['reward']!=allowed+fees:raise ValueError('incorrect coinbase')
        ident=c.coinbase_id(b);db.execute('INSERT INTO seen VALUES (?)',(ident,))
        if b['reward']:db.execute('INSERT INTO utxo(tid,idx,owner,amount,maturity,asset) VALUES (?,?,?,?,?,?)',(ident,0,b['miner'],b['reward'],h+c.MATURITY,'CTB'))
        # Every transaction conserves value minus fees; coinbase adds exactly fees + subsidy.
        issued+=allowed
        if not 0<=issued<=c.MINING_CAP:raise ValueError('supply cap')
        db.execute('INSERT INTO blocks VALUES (?,?)',(h,raw));db.executemany('UPDATE meta SET value=? WHERE key=?',[(str(h),'height'),(digest,'tip'),(str(issued),'issued'),(str(work+c.work(target)),'work')])
        return self.status(db)
    def _repool(self,db,pool):
        db.execute('DELETE FROM pool');keep=[]
        for item in pool:
            if len(keep)>=c.MAX_TX:break
            try:
                self.build_template(db,'01'*32,keep+[item]);keep.append(item);db.execute('INSERT INTO pool(body) VALUES (?)',(c.canonical(item),))
            except (ValueError,TypeError,KeyError,InvalidSignature,OverflowError):pass
    def _undo_tip(self,db):
        h,tip,_,_=self.meta(db)
        if h==0:raise ValueError('cannot undo genesis')
        row=db.execute('SELECT body FROM undo WHERE height=?',(h,)).fetchone()
        if not row:raise ValueError('undo history unavailable; rebuild from verified chain')
        j=node.decode(row[0]);block=node.decode(db.execute('SELECT body FROM blocks WHERE height=?',(h,)).fetchone()[0])
        for t,i,old in j['outputs']:
            db.execute('DELETE FROM utxo WHERE tid=? AND idx=?',(t,i))
            if old is not None:
                if len(old)==3:old=old+['CTB']
                db.execute('INSERT INTO utxo(tid,idx,owner,amount,maturity,asset) VALUES (?,?,?,?,?,?)',(t,i,*old))
        for tid in j['seen']:db.execute('DELETE FROM seen WHERE tid=?',(tid,))
        db.execute('DELETE FROM blocks WHERE height=?',(h,));db.execute('DELETE FROM undo WHERE height=?',(h,))
        db.executemany('UPDATE meta SET value=? WHERE key=?',[(str(v),k) for k,v in zip(('height','tip','issued','work'),j['previous'])])
        return block['transactions']
    def adopt(self,ancestor,ancestor_hash,blocks):
        # Operator-only interface. Remote callers do not get unrestricted reorg endpoints.
        if type(ancestor) is not int or ancestor<0 or type(blocks) is not list or not blocks:raise ValueError('bad branch')
        tx.hexbytes(ancestor_hash,32)
        with self.connection(True) as db:
            old_height,_,_,old_work=self.meta(db)
            if old_height>=network.CHECKPOINT_HEIGHT and ancestor<network.CHECKPOINT_HEIGHT:raise ValueError('fork before activation checkpoint')
            if ancestor>old_height:raise ValueError('unknown ancestor')
            row=db.execute('SELECT body FROM blocks WHERE height=?',(ancestor,)).fetchone()
            if not row or c.hash_block(node.decode(row[0]))!=ancestor_hash:raise ValueError('ancestor changed')
            pending=self.pool(db);orphan=[]
            for _ in range(old_height-ancestor):orphan.insert(0,self._undo_tip(db))
            for b in blocks:self._append(db,b)
            if self.meta(db)[3]<=old_work:raise ValueError('branch lacks greater verified work')
            self._repool(db,[item for group in orphan for item in group]+pending)
            return self.status(db)
    def allow_request(self,ip,write):
        minute=int(time.time())//60;kind='post' if write else 'get'
        with self.connection(True) as db:
            db.execute('DELETE FROM rate WHERE minute<?',(minute-1,))
            buckets=[('global:'+kind,240 if write else 1200),('ip:'+ip+':'+kind,20 if write else 100)]
            for key,limit in buckets:
                r=db.execute('SELECT n FROM rate WHERE bucket=? AND minute=?',(key,minute)).fetchone()
                if r and r[0]>=limit:return False
            for key,_ in buckets:
                db.execute('INSERT INTO rate VALUES (?,?,1) ON CONFLICT(bucket,minute) DO UPDATE SET n=n+1',(key,minute))
            return True
