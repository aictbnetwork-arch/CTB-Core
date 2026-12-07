"""CTB V7 read-only validating node preview. No wallet, keys, mining or admin API."""
import argparse, json, os, pathlib, sqlite3, sys, tempfile, threading, time
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit, parse_qs
ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'core'))
import consensus as c, asset_tx as assets, network, node
from store import Store
from cryptography.exceptions import InvalidSignature
MANIFEST = json.loads((ROOT / 'release.json').read_text(encoding='utf-8'))
RELEASE = MANIFEST['release_id']
SEEDS = ['https://golddtrader.com/ctb-mainnet', 'https://mybirdfarm.com/ctb-mainnet']
MAX_HEIGHT = 100_000  # preview resource ceiling, not a consensus limit
LOCK = threading.RLock()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_release():
    require(assets.release_id() == RELEASE and assets.ACTIVATION == MANIFEST['activation'], 'local consensus release mismatch')
    require((network.NETWORK, network.GENESIS, network.CHECKPOINT) == (MANIFEST['network'], MANIFEST['genesis'], MANIFEST['checkpoint']), 'wrong release network')


def read_peer(peer):
    info = node.request(peer, '/health')
    network.check_peer(info)
    require(info.get('asset_release') == RELEASE and info.get('asset_activation') == MANIFEST['activation'], 'peer release mismatch: update required')
    require(type(info.get('height')) is int and network.CHECKPOINT_HEIGHT <= info['height'] <= MAX_HEIGHT, 'preview height limit or invalid height')
    require(type(info.get('chainwork')) is str and info['chainwork'].isascii() and info['chainwork'].isdecimal() and len(info['chainwork']) <= 90, 'invalid chainwork')
    require(isinstance(info.get('tip'), str) and len(info['tip']) == 64, 'invalid tip')
    return info


def page(peer, start, limit):
    reply = node.request(peer, f'/blocks?start={start}&limit={limit}')
    rows = reply.get('blocks')
    require(reply.get('start') == start and isinstance(rows, list) and 1 <= len(rows) <= limit, 'invalid page')
    require(all(type(b) is dict and b.get('height') == start+i for i,b in enumerate(rows)), 'invalid block sequence')
    return rows


def check_anchor(store):
    height = MANIFEST['baseline_height']
    if store.health()['height'] >= height:
        require(c.hash_block(store.page(height,1)['blocks'][0]) == MANIFEST['baseline_tip'], 'preview historical anchor mismatch')


def fill(store, peer, info):
    local = store.health()
    require(info['height'] >= local['height'], 'peer shorter than candidate')
    require(c.hash_block(page(peer,local['height'],1)[0]) == local['tip'], 'peer prefix mismatch')
    while local['height'] < info['height']:
        start = local['height'] + 1
        rows = page(peer,start,min(16,info['height']-start+1))
        # Store.adopt verifies every block, signatures, maturity, monetary rules and cumulative work in a SQL transaction.
        local = store.adopt(local['height'],local['tip'],rows)
        check_anchor(store)
    require(local['tip'] == info['tip'] and local['chainwork'] == info['chainwork'], 'peer changed or advertised invalid work')
    return local


def verified_copy(db, peer, info):
    # Stage the complete candidate independently. Do not expose or replace the accepted chain until validation succeeds.
    fd, name = tempfile.mkstemp(prefix='ctb-candidate-', suffix='.sqlite3', dir=db.parent)
    os.close(fd)
    candidate = pathlib.Path(name)
    try:
        with LOCK:
            current = Store(db).health()
            if info['height'] >= current['height'] and c.hash_block(page(peer,current['height'],1)[0]) == current['tip']:
                # Snapshot the already validated prefix; only new blocks need replay.
                from contextlib import closing
                with closing(sqlite3.connect(db)) as source, closing(sqlite3.connect(candidate)) as target:
                    source.backup(target)
        trial = Store(candidate)
        result = fill(trial,peer,info)
        check_anchor(trial)
        with LOCK:
            current = Store(db).health()
            require(int(result['chainwork']) > int(current['chainwork']), 'candidate has no greater verified work')
            os.replace(candidate, db)
        return result
    finally:
        candidate.unlink(missing_ok=True)


def sync(db, peers):
    check_release()
    with LOCK:
        local=Store(db).health()
        check_anchor(Store(db))
    errors=[]
    for peer in peers:
        try:
            info=read_peer(peer)
            if int(info['chainwork']) <= int(local['chainwork']):
                if info['height']==local['height'] and info['tip']==local['tip'] and info['chainwork']==local['chainwork']:
                    print('PEER_AGREES',peer,local['height'],flush=True)
                continue
            local=verified_copy(db,peer,info)
            print('VERIFIED_CHAIN',peer,local['height'],local['tip'],flush=True)
        except (ValueError,TypeError,KeyError,IndexError,AttributeError,OSError,InvalidSignature,OverflowError,RecursionError) as exc:
            errors.append(peer+': '+type(exc).__name__)
            print('PEER_REJECTED',peer,type(exc).__name__,flush=True)
    if len(errors)==len(peers):
        raise RuntimeError('No peer could be verified: '+', '.join(errors))
    return local


def health(db):
    with LOCK:
        h=Store(db).health()
    return dict(h,asset_release=RELEASE,asset_activation=assets.ACTIVATION,asset_active=assets.active(h['height']+1),public_mining=False,read_only=True,protocol_pools=assets.PROTOCOL_POOLS,external_bridge_active=False,preview=True)


def serve(db, bind, port, peers, interval):
    class Handler(BaseHTTPRequestHandler):
        def respond(self,status,body):
            raw=c.canonical(body);self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(raw)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(raw)
        def setup(self):
            super().setup();self.connection.settimeout(5)
        def do_GET(self):
            try:
                p=urlsplit(self.path); path=p.path.removeprefix('/ctb-mainnet')
                with LOCK:
                    s=Store(db)
                    if path in ('','/','/health'):
                        return self.respond(200,health(db))
                    if path=='/peers':
                        return self.respond(200,dict(network=network.NETWORK,genesis=network.GENESIS,peers=peers))
                    if path=='/blocks':
                        q=parse_qs(p.query,max_num_fields=2);start=int(q.get('start',['0'])[0]);limit=int(q.get('limit',['16'])[0]);require(0<=start<=MAX_HEIGHT and 1<=limit<=16,'page bounds');return self.respond(200,s.page(start,limit))
                    if path.startswith('/balance/'):
                        return self.respond(200,s.balance(path[9:]))
                self.respond(404,{'error':'route'})
            except (ValueError,KeyError,TypeError,OverflowError):self.respond(400,{'error':'invalid request'})
        def do_POST(self):self.respond(405,{'error':'read-only preview'})
    stop=threading.Event()
    def loop():
        while not stop.is_set():
            try:sync(db,peers)
            except Exception as e:print('SYNC_ERROR',type(e).__name__,str(e),flush=True)
            stop.wait(interval)
    worker=threading.Thread(target=loop,daemon=True);worker.start()
    try:
        with HTTPServer((bind,port),Handler) as server:
            print(f'READ_ONLY_NODE http://{bind}:{port}/ctb-mainnet/health',flush=True);server.serve_forever()
    finally:stop.set()


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['sync','status','serve']);p.add_argument('--data',type=pathlib.Path,default=pathlib.Path.home()/'.ctb-v7-preview');p.add_argument('--peer',action='append');p.add_argument('--bind',default='127.0.0.1');p.add_argument('--port',type=int,default=18745);p.add_argument('--interval',type=int,default=300);a=p.parse_args()
    check_release();require(30<=a.interval<=86400 and 1<=a.port<=65535,'invalid interval or port');a.data.mkdir(parents=True,exist_ok=True,mode=0o700);db=a.data/'chain.sqlite3';peers=[node.endpoint(x) for x in (a.peer or SEEDS)];require(1<=len(peers)<=8,'choose one to eight peers');Store(db);check_anchor(Store(db))
    if a.command=='sync':print(json.dumps(sync(db,peers),indent=2))
    elif a.command=='status':print(json.dumps(health(db),indent=2))
    else:serve(db,a.bind,a.port,peers,a.interval)


if __name__=='__main__':main()
