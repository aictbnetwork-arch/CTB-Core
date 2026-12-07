"""Experimental multi-asset transaction rules. No live activation, custody or external proof oracle."""
import hashlib, json
from collections import Counter
from cryptography.hazmat.primitives.asymmetric import ec, utils
from cryptography.hazmat.primitives import hashes
import tx, order_rules, pool_rules, bridge_rules
from consensus_policy import MAX_SUPPLY
ASSETS = frozenset(('CTB','CTBUSDT','CTBGOLD','CTBBTC','CTBETH','CTBTRX','CTBSOL'))
LIMIT = 2**53-1
DOMAIN = b'CTB-MULTIASSET-RC1\0'
# Deliberately unset. Do not activate on any live node. A release must pin height and authority in code.
ACTIVATION = 900
AUTHORITY = None
LIQUIDITY_OWNER = 'c4f6bf3a20f26e7d0287b3abd83fe655b2c6499a7b62a3392d4efe4aa96ea075'
PROTOCOL_POOLS = True
BRIDGE_CONFIG = None

def active(height):
    return ACTIVATION is not None and height >= ACTIVATION and ((PROTOCOL_POOLS and AUTHORITY is None and LIQUIDITY_OWNER==pool_rules.OWNER) or (not PROTOCOL_POOLS and AUTHORITY is not None))

def amount(v):
    if type(v) is not int or not 0 < v <= LIMIT: raise ValueError('invalid amount')
    return v

def canonical(body):
    if type(body) is not dict or set(body) != {'version','inputs','outputs','operation','asset','quantity','proof'} or type(body['version']) is not int or body['version'] != 2: raise ValueError('bad asset transaction')
    ins, outs = body['inputs'], body['outputs']
    if type(ins) is not list or type(outs) is not list or not 1 <= len(ins) <= 128 or not 1 <= len(outs) <= 128: raise ValueError('bad count')
    used=set()
    for x in ins:
        if type(x) is not dict or set(x) not in ({'txid','index','public_key'}, {'txid','index','public_key','order'}, {'txid','index','public_key','pool'}): raise ValueError('bad input')
        tx.hexbytes(x['txid'],32); p=tx.hexbytes(x['public_key'],33)
        if p[0] not in (2,3) or type(x['index']) is not int or not 0 <= x['index'] < 128: raise ValueError('bad input')
        k=(x['txid'],x['index'])
        if k in used: raise ValueError('duplicate input')
        used.add(k)
        if 'order' in x:order_rules.lock(x['order'],ASSETS,LIMIT)
        if 'pool' in x and x['pool'] is not True:raise ValueError('bad pool flag')
    for x in outs:
        if type(x) is not dict or set(x) not in ({'owner','amount','asset'}, {'owner','amount','asset','order'}) or x['asset'] not in ASSETS or tx.hexbytes(x['owner'],32)==bytes(32): raise ValueError('bad asset output')
        amount(x['amount'])
        if 'order' in x:
            o=x['order']
            if x['owner']!=order_rules.lock(o,ASSETS,LIMIT) or x['amount']!=o['quantity'] or x['asset']!=o['sell']:raise ValueError('invalid order lock')
    op=body['operation']
    if op!='transfer' and any('order' in x for x in ins+outs):raise ValueError('orders require transfer')
    if sum('order' in x for x in ins)>2:raise ValueError('at most two orders per settlement')
    if op=='transfer':
        if (body['asset'],body['quantity'],body['proof']) != ('',0,'') or type(body['quantity']) is not int: raise ValueError('bad transfer metadata')
    elif op in ('issue','burn'):
        if body['asset'] not in ASSETS-{'CTB'}: raise ValueError('native issuance forbidden')
        amount(body['quantity']);tx.hexbytes(body['proof'],32)
        if body['proof']=='0'*64: raise ValueError('empty attestation')
    else: raise ValueError('bad operation')
    return DOMAIN+json.dumps(body,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')

def ident(body):return hashlib.sha256(canonical(body)).hexdigest()
def proof_id(body):return hashlib.sha256(b'CTB-ASSET-PROOF-RC1\0'+bytes.fromhex(body['proof'])).hexdigest()
def sig(key,message):
    r,s=utils.decode_dss_signature(key.sign(message,ec.ECDSA(hashes.SHA256())))
    return utils.encode_dss_signature(r,min(s,tx.ORDER-s)).hex()
def verify(pub,signature,message):
    if type(signature) is not str or not 16 <= len(signature) <= 144: raise ValueError('bad signature')
    der=tx.hexbytes(signature,len(signature)//2);r,s=utils.decode_dss_signature(der)
    if not 0<r<tx.ORDER or not 0<s<=tx.ORDER//2:raise ValueError('noncanonical signature')
    ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256K1(),pub).verify(der,message,ec.ECDSA(hashes.SHA256()))

def sign_input(body,index,key):
    if type(index) is not int or not 0<=index<len(body['inputs']) or tx.public_key(key).hex()!=body['inputs'][index]['public_key']: raise ValueError('wrong input key')
    return sig(key,canonical(body)+b'INPUT'+index.to_bytes(4,'big'))
def authorize(body,key):return {'public_key':tx.public_key(key).hex(),'signature':sig(key,canonical(body)+b'RESERVE')}

def apply(item,utxos,maturity,seen,height,pool_inventory=None):
    if not active(height):raise ValueError('asset protocol inactive')
    if set(item)!={'tx','signatures','authority'}:raise ValueError('bad signed asset item')
    body=item['tx'];raw=canonical(body);tid=ident(body);op=body['operation'];sigs=item['signatures']
    if tid in seen or type(sigs) is not list or len(sigs)!=len(body['inputs']):raise ValueError('duplicate or missing signatures')
    markers={tid}; incoming=Counter(); outgoing=Counter(); spent=[]; settlements=[]; normal_owners=set(); normal_amounts=Counter(); pool_inputs=set(); pool_before=Counter(); pool_signers=set()
    for i,x in enumerate(body['inputs']):
        k=(x['txid'],x['index']);prev=utxos.get(k);pub=tx.hexbytes(x['public_key'],33)
        if prev is None or height<maturity.get(k,0):raise ValueError('spent or immature')
        signer=tx.owner(pub)
        if 'pool' in x:
            if not PROTOCOL_POOLS or prev['owner']!=pool_rules.OWNER:raise ValueError('not a protocol pool output')
            pool_inputs.add(k);pool_before[prev.get('asset','CTB')]+=prev['amount'];pool_signers.add(signer)
        elif PROTOCOL_POOLS and prev['owner']==pool_rules.OWNER:raise ValueError('protocol pool requires covenant')
        elif 'order' in x:
            o=x['order']
            if prev['owner']!=order_rules.lock(o,ASSETS,LIMIT) or prev.get('asset','CTB')!=o['sell'] or prev['amount']!=o['quantity']:raise ValueError('wrong order UTXO')
            settlements.append((o,signer))
        else:
            if prev['owner']!=signer:raise ValueError('wrong owner')
            normal_owners.add(signer);normal_amounts[prev.get('asset','CTB')]+=prev['amount']
        verify(pub,sigs[i],raw+b'INPUT'+i.to_bytes(4,'big'));incoming[prev.get('asset','CTB')]+=amount(prev['amount']);spent.append(k)
    for o in body['outputs']:outgoing[o['asset']]+=o['amount']
    for out in body['outputs']:
        if PROTOCOL_POOLS and 'order' in out and (out['order'].get('fee_bps')!=pool_rules.FEE_BPS or out['order'].get('fee_owner')!=pool_rules.OWNER):raise ValueError('protocol order fee required')
        if 'order' in out and 'fee_bps' in out['order'] and out['order']['fee_owner']!=LIQUIDITY_OWNER:raise ValueError('unapproved liquidity destination')
    if pool_inputs:
        full=pool_rules.inventory_keys(utxos,set(pool_before)) if pool_inventory is None else pool_inventory
        if settlements:
            pool_rules.validate_order(body,settlements,pool_inputs,pool_before,normal_owners,normal_amounts,pool_signers,incoming,outgoing,full)
        else:
            pool_rules.validate(body,pool_inputs,pool_before,normal_owners,pool_signers,incoming,outgoing,full)
    if settlements and not pool_inputs:
        if len(settlements)==2:
            (left,signer),(right,other)=settlements
            if signer!=other or signer in (left['maker'],right['maker']) or normal_owners!={signer}:raise ValueError('independent relayer required')
            if set(normal_amounts)!={'CTB'} or not order_rules.can_match(left,right):raise ValueError('incompatible orders or sponsor inputs')
            # No relayer may redirect principal or price improvement. Exact payouts plus its own CTB change.
            payout=order_rules.matched_outputs(left,right,ASSETS,LIMIT)
            fee=incoming['CTB']-outgoing['CTB']
            change=normal_amounts['CTB']-fee
            if not 0<fee<=normal_amounts['CTB']:raise ValueError('relayer fee')
            if change:payout.append(dict(owner=signer,asset='CTB',amount=change))
            def totals(rows):
                result=Counter()
                for o in rows:result[(o['owner'],o['asset'],json.dumps(o.get('order'),sort_keys=True))]+=o['amount']
                return result
            if totals(payout)!=totals(body['outputs']):raise ValueError('invalid matched payouts')
        else:
            if any('order' in o for o in body['outputs']):raise ValueError('no nested settlement')
            order,signer=settlements[0]
            if normal_owners-{signer}:raise ValueError('settlement must be funded by signer')
            if signer!=order['maker']:
                gross=order['price_total'];required=Counter()
                for out in order_rules.payout(order,gross)+[dict(owner=signer,asset=order['sell'],amount=order['quantity'])]:required[(out['owner'],out['asset'])]+=out['amount']
                actual=Counter()
                for out in body['outputs']:actual[(out['owner'],out['asset'])]+=out['amount']
                if any(actual[k]<v for k,v in required.items()):raise ValueError('order price or delivery violated')
    if op=='transfer':
        if item['authority'] is not None:raise ValueError('unexpected authority')
    else:
        if PROTOCOL_POOLS:
            if BRIDGE_CONFIG is None:raise ValueError('external bridge proof protocol not enabled; no authority mint')
            bridge_rules.validate(BRIDGE_CONFIG,body,item['authority'],normal_owners,incoming,outgoing)
        else:
            a=item['authority']
            if type(a) is not dict or set(a)!={'public_key','signature'}:raise ValueError('missing reserve attestation')
            pub=tx.hexbytes(a['public_key'],33)
            if tx.owner(pub)!=AUTHORITY:raise ValueError('wrong reserve authority')
            verify(pub,a['signature'],raw+b'RESERVE')
        proof=proof_id(body)
        if proof in seen:raise ValueError('duplicate reserve attestation')
        markers.add(proof)
        if op=='issue':incoming[body['asset']]+=body['quantity']
        else:outgoing[body['asset']]+=body['quantity']
    fee=incoming['CTB']-outgoing['CTB']
    if fee<0 or incoming['CTB']>MAX_SUPPLY or outgoing['CTB']>MAX_SUPPLY:raise ValueError('native overspend')
    if any(incoming[a]!=outgoing[a] or incoming[a]>LIMIT for a in ASSETS-{'CTB'}):raise ValueError('asset conservation')
    new=dict(utxos);mat=dict(maturity)
    for k in spent:del new[k];mat.pop(k,None)
    for i,o in enumerate(body['outputs']):
        k=(tid,i)
        if k in new:raise ValueError('duplicate output')
        new[k]={'owner':o['owner'],'amount':o['amount']}
        if o['asset']!='CTB':new[k]['asset']=o['asset']
    # Per-asset circulating supply bound, separate from native issuance.
    totals=Counter()
    for o in new.values():totals[o.get('asset','CTB')]+=o['amount']
    if any(totals[a]>LIMIT for a in ASSETS-{'CTB'}):raise ValueError('asset supply limit')
    return new,mat,seen|markers,fee


def release_id():
    from pathlib import Path
    root=Path(__file__).resolve().parent
    h=hashlib.sha256(b'CTB-ASSET-RELEASE\0')
    for name in ('asset_tx.py','order_rules.py','consensus.py','consensus_policy.py','network.py','tx.py','pool_rules.py','emission.py','store.py','bridge_rules.py'):
        h.update(name.encode()+b'\0'+hashlib.sha256((root/name).read_bytes()).digest())
    h.update(json.dumps([ACTIVATION,AUTHORITY,LIQUIDITY_OWNER,PROTOCOL_POOLS],separators=(',',':')).encode())
    if BRIDGE_CONFIG is not None:h.update(json.dumps(bridge_rules.config(BRIDGE_CONFIG),sort_keys=True,separators=(',',':')).encode())
    return h.hexdigest()
