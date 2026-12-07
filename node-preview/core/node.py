"""RC2 client: operator-selected HTTPS nodes; no server-side arbitrary URL fetch."""
import json, urllib.request, urllib.parse, os
import network
import consensus as c
DEFAULT_URL=os.environ.get('CTB_MAINNET_URL','https://golddtrader.com/ctb-mainnet').rstrip('/')

def decode(raw):
    def pairs(items):
        d={}
        for k,v in items:
            if k in d:raise ValueError('duplicate JSON key')
            d[k]=v
        return d
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('invalid JSON constant')))

def endpoint(url):
    p=urllib.parse.urlsplit(url)
    if not p.hostname or p.username or p.password or p.query or p.fragment or (p.scheme!='https' and not (p.scheme=='http' and p.hostname in ('127.0.0.1','localhost','::1'))):raise ValueError('HTTPS required (HTTP only for loopback tests)')
    return url.rstrip('/')

def request(url,path,body=None,token=None):
    url=endpoint(url)
    if not path.startswith('/') or path.startswith('//'):raise ValueError('bad path')
    headers={'Accept':'application/json'}
    if body is not None:
        headers['Content-Type']='application/json'
        if token is not None:
            if len(token)!=64:raise ValueError('invalid pilot token')
            headers['X-CTB-Pilot']=token
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*a,**kw):return None
    req=urllib.request.Request(url+path,data=None if body is None else c.canonical(body),headers=headers)
    with urllib.request.build_opener(NoRedirect()).open(req,timeout=15) as r:raw=r.read(2*1024*1024+1)
    if len(raw)>2*1024*1024:raise ValueError('response too large')
    return decode(raw)

def read_state(url):
    info=request(url,'/health')
    network.check_peer(info)
    height=info['height']
    if type(height) is not int or not network.CHECKPOINT_HEIGHT<=height<c.MAX_BLOCKS:raise ValueError('height limit')
    s=c.empty();start=0
    while start<=height:
        page=request(url,f'/blocks?start={start}&limit=16')
        blocks=page['blocks']
        if page['start']!=start or not isinstance(blocks,list) or not 1<=len(blocks)<=16 or start+len(blocks)>height+17:raise ValueError('bad block page')
        for b in blocks:
            if start>height:break
            if start==0:
                if c.canonical(b)!=c.canonical(c.GENESIS):raise ValueError('wrong genesis')
            else:s=c.append(s,b)
            start+=1
    if c.hash_block(s.chain[-1])!=info['tip']:raise ValueError('tip changed; retry')
    return s
