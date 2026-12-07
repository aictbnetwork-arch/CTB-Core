"""Bounded, experimental CTB RC2 network. Not production consensus."""
import hashlib, json, time, copy
from dataclasses import dataclass
from consensus_policy import UNIT, MAX_SUPPLY, PIONEER_RESERVE, MINING_CAP, subsidy, TARGET_SECONDS
import tx
import asset_tx
import network
import emission
from consensus_policy import issuance_before
NETWORK=network.NETWORK
DOMAIN=b'CTB-MAINNET-CANDIDATE-BLOCK-V1\0'
POW_LIMIT=(1<<248)-1
RETARGET=10
MATURITY=10
MAX_BLOCKS=2**53-1  # integer representation bound, not a pilot block quota
MAX_BLOCK_BYTES=65536
MAX_CHAIN_BYTES=2**63-1  # storage integer representation bound
MAX_TX=32
GENESIS_TIME=1796400000
ZERO='0'*64
# Locked reserve commitment at genesis. No spendable genesis outputs.
GENESIS={'network':network.CANDIDATE,'height':0,'previous':ZERO,'timestamp':GENESIS_TIME,'target':f'{POW_LIMIT:064x}', 'nonce':140,'miner':ZERO,'reward':0,'transactions':[], 'reserve':PIONEER_RESERVE}

def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
def hash_block(b):
    domain = DOMAIN if b['height'] <= network.CHECKPOINT_HEIGHT else b'CTB-MAINNET-BLOCK-V1\0'
    return hashlib.sha256(hashlib.sha256(domain+canonical(b)).digest()).hexdigest()

def tx_domain(height):
    return tx.LEGACY_DOMAIN if height <= network.CHECKPOINT_HEIGHT else tx.DOMAIN
GENESIS_HASH=hash_block(GENESIS)
def fail_if(b,msg):
    if b:raise ValueError(msg)
def integer(v,lo,hi):return type(v) is int and lo<=v<=hi
def work(target):return (1<<256)//(target+1)
# This source candidate has no mainnet cutover assigned. Release this constant
# identically on all clients only after operator coordination and replay.
ACTIVATION_HEIGHT = None

def upgraded(height):
    return ACTIVATION_HEIGHT is not None and height >= ACTIVATION_HEIGHT

def block_reward(height):
    if not upgraded(height):
        return subsidy(height - 1)
    previous_issuance = issuance_before(ACTIVATION_HEIGHT - 1)
    return emission.reward(height - ACTIVATION_HEIGHT, previous_issuance)

def target_for_window(window, height):
    previous = int(window[-1]['target'], 16)
    if upgraded(height):
        offset = height - ACTIVATION_HEIGHT
        if offset == 0:
            return max(1, previous // 4)
        if offset % RETARGET:
            return previous
        expected = RETARGET * 600
        elapsed = window[-1]['timestamp'] - window[-RETARGET-1]['timestamp']
    else:
        if height <= RETARGET or (height-1) % RETARGET:
            return previous
        expected = (RETARGET-1) * TARGET_SECONDS
        elapsed = window[-1]['timestamp'] - window[-RETARGET]['timestamp']
    elapsed = max(expected//4, min(expected*4, elapsed))
    return max(1, min(POW_LIMIT, previous * elapsed // expected))

def next_target(chain):
    return target_for_window(chain[-11:], len(chain))

def time_floor(window, height):
    minimum = median_time(window) + 1
    if upgraded(height):
        minimum = max(minimum, window[-1]['timestamp'] + 1)
    return minimum

def future_limit(height):
    return 1200 if upgraded(height) else 7200

def median_time(chain):
    stamps=sorted(b['timestamp'] for b in chain[-11:]);return stamps[len(stamps)//2]
def coinbase_id(b):
    prefix = b'CTB-MAINNET-CANDIDATE-COINBASE\0' if b['height'] <= network.CHECKPOINT_HEIGHT else b'CTB-MAINNET-COINBASE\0'
    return hashlib.sha256(prefix+bytes.fromhex(hash_block(b))).hexdigest()
@dataclass
class State:
    chain:list
    utxos:dict
    maturity:dict
    seen:set
    issued:int
    chainwork:int
    encoded_bytes:int

def empty():return State([copy.deepcopy(GENESIS)],{}, {},set(),0,0,len(canonical(GENESIS)))
def apply_tx(item,utxos,maturity,seen,height,pool_inventory=None):
    if isinstance(item,dict) and isinstance(item.get('tx'),dict) and item['tx'].get('version')==2:
        return asset_tx.apply(item,utxos,maturity,seen,height,pool_inventory)
    fail_if(type(item) is not dict or set(item)!={'tx','signatures'},'bad signed transaction')
    body=item['tx']; raw=tx.canonical(body,tx_domain(height)); ident=hashlib.sha256(raw).hexdigest()
    fail_if(ident in seen,'repeated transaction')
    for i in body['inputs']:
        k=(i['txid'],i['index']);fail_if(height<maturity.get(k,0),'immature coinbase')
        if asset_tx.PROTOCOL_POOLS and asset_tx.active(height):fail_if(utxos.get(k,{}).get('owner')==asset_tx.pool_rules.OWNER,'protocol pool covenant required')
    new,fee,tid=tx.validate_and_apply(body,item['signatures'],utxos,tx_domain(height))
    newmat=dict(maturity)
    for i in body['inputs']:newmat.pop((i['txid'],i['index']),None)
    return new,newmat,seen|{tid},fee

def append(s,b,now=None):
    now=int(time.time()) if now is None else now
    fail_if(type(b) is not dict or set(b)!=set(GENESIS),'bad block fields')
    h=len(s.chain);fail_if(h>=MAX_BLOCKS,'height out of range')
    fail_if(b['network']!=network.chain_id(h) or type(b['height']) is not int or b['height']!=h or b['previous']!=hash_block(s.chain[-1]),'bad chain linkage')
    fail_if(type(b['reserve']) is not int or b['reserve']!=0,'reserve cannot be issued')
    fail_if(not integer(b['timestamp'],time_floor(s.chain,h),now+future_limit(h)),'bad timestamp')
    target=next_target(s.chain);fail_if(b['target']!=f'{target:064x}' or not integer(b['nonce'],0,2**64-1),'bad difficulty or nonce')
    fail_if(tx.hexbytes(b['miner'],32)==bytes(32),'bad miner')
    size=len(canonical(b));fail_if(size>MAX_BLOCK_BYTES,'block size limit')
    network.check_boundary(h, hash_block(b), b['previous'])
    fail_if(int(hash_block(b),16)>target,'invalid PoW')
    items=b['transactions'];fail_if(type(items) is not list or len(items)>MAX_TX,'bad transaction count')
    u,m,seen=dict(s.utxos),dict(s.maturity),set(s.seen);fees=0
    for item in items:
        u,m,seen,fee=apply_tx(item,u,m,seen,h);fees+=fee
    allowed=min(block_reward(h),MINING_CAP-s.issued)
    fail_if(not integer(b['reward'],0,MAX_SUPPLY) or b['reward']!=allowed+fees,'incorrect coinbase')
    ident=coinbase_id(b);fail_if(ident in seen,'duplicate coinbase')
    if b['reward']:
        k=(ident,0);u[k]={'owner':b['miner'],'amount':b['reward']};m[k]=h+MATURITY
    issued=s.issued+allowed
    fail_if(issued>MINING_CAP or PIONEER_RESERVE+issued>MAX_SUPPLY or sum(x['amount'] for x in u.values() if x.get('asset','CTB')=='CTB')!=issued,'supply invariant')
    return State(s.chain+[copy.deepcopy(b)],u,m,seen|{ident},issued,s.chainwork+work(target),s.encoded_bytes+size)

def replay(chain,now=None):
    fail_if(type(chain) is not list or not 1<=len(chain)<=MAX_BLOCKS,'bad chain length')
    fail_if(canonical(chain[0])!=canonical(GENESIS),'wrong genesis')
    s=empty()
    for b in chain[1:]:s=append(s,b,now)
    return s

def template(s,owner,items=(),now=None):
    tx.hexbytes(owner,32);fail_if(owner==ZERO,'bad miner')
    h=len(s.chain);fail_if(h>=MAX_BLOCKS,'height out of range');u,m,seen=s.utxos,s.maturity,s.seen;fees=0
    items=list(items);fail_if(len(items)>MAX_TX,'too many transactions')
    for item in items:u,m,seen,fee=apply_tx(item,u,m,seen,h);fees+=fee
    now=int(time.time()) if now is None else now
    stamp=max(now,time_floor(s.chain,h));fail_if(stamp>now+future_limit(h),'clock drift')
    return dict(network=network.chain_id(h),height=h,previous=hash_block(s.chain[-1]),timestamp=stamp,target=f'{next_target(s.chain):064x}',nonce=0,miner=owner,reward=min(block_reward(h),MINING_CAP-s.issued)+fees,transactions=items,reserve=0)

def mine(b,limit=2_000_000):
    b=copy.deepcopy(b);target=int(b['target'],16)
    for n in range(limit):
        b['nonce']=n
        if int(hash_block(b),16)<=target:return b
    raise ValueError('nonce search limit; retry with new template')

def status(s):return dict(network=NETWORK,mainnet=len(s.chain)-1>network.CHECKPOINT_HEIGHT,checkpoint=network.CHECKPOINT,genesis=GENESIS_HASH,height=len(s.chain)-1,tip=hash_block(s.chain[-1]),chainwork=str(s.chainwork),target=f'{next_target(s.chain):064x}',issued_units=s.issued,locked_reserve_units=PIONEER_RESERVE,max_supply_units=MAX_SUPPLY)

def balance(s,owner):
    tx.hexbytes(owner,32);h=len(s.chain)
    outputs=[dict(txid=k[0],index=k[1],amount=v['amount'],spendable_at=s.maturity.get(k,0)) for k,v in sorted(s.utxos.items()) if v['owner']==owner and v.get('asset','CTB')=='CTB']
    return dict(owner=owner,next_height=h,outputs=outputs,spendable=sum(x['amount'] for x in outputs if x['spendable_at']<=h),total=sum(x['amount'] for x in outputs))
