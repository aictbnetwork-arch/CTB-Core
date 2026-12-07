"""Deterministic single-validator bridge rules; no network calls in consensus.
Trust model: one fixed trusted validator (1/1), not a permissionless light client.
"""
import hashlib
from collections import Counter
from cryptography.hazmat.primitives.asymmetric import ec, utils
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature
import network, tx

DOMAIN=b'CTB-TRON-USDT-BRIDGE-V1\0'
MAX_MICRO=(2**53-1)//100
TOKEN='a614f803b6fd780986a42c78ec9c7f77e6ded13c'

def check(ok,msg):
    if not ok:raise ValueError(msg)

def nonzero(value,n):
    b=tx.hexbytes(value,n);check(any(b),'zero bridge identifier');return b

def uint(value,n):
    check(type(value) is int and 0<value<1<<(n*8),'invalid bridge integer')
    return value.to_bytes(n,'big')

def tron_config(raw):
    check(type(raw) is dict and set(raw)=={'vault','validators','threshold','confirmations'},'invalid bridge configuration')
    nonzero(raw['vault'],20)
    pubs=raw['validators'];q=raw['threshold'];depth=raw['confirmations']
    check(type(pubs) is list and len(pubs)==1 and all(type(p) is str for p in pubs),'exactly one validator public key required')
    check(pubs==sorted(set(pubs)),'unique sorted validator keys required')
    for pub in pubs:ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256K1(),tx.hexbytes(pub,33))
    check(type(q) is int and q==1,'threshold must be 1')
    check(type(depth) is int and 60<=depth<=10000,'CTB redemption confirmation depth')
    return dict(vault=raw['vault'],validators=list(pubs),threshold=q,confirmations=depth)

def evm_config(raw):
    check(type(raw) is dict and set(raw)=={'vault','validators','threshold','confirmations','chain_id'},'invalid EVM bridge configuration')
    check(type(raw['chain_id']) is int and raw['chain_id']==1,'only Ethereum mainnet reserves accepted')
    base=tron_config({k:v for k,v in raw.items() if k!='chain_id'})
    return dict(base,chain_id=raw['chain_id'])

def config(raw):
    if type(raw) is dict and 'bridges' in raw:
        check(set(raw)=={'bridges'} and type(raw['bridges']) is dict and bool(raw['bridges']) and set(raw['bridges'])<={'CTBUSDT','CTBETH'},'invalid bridge registry')
        return {'bridges':{k:(tron_config(v) if k=='CTBUSDT' else evm_config(v)) for k,v in sorted(raw['bridges'].items())}}
    return tron_config(raw)

def for_asset(raw,asset):
    cfg=config(raw)
    if 'bridges' in cfg:
        check(asset in cfg['bridges'],'asset bridge unavailable');return cfg['bridges'][asset]
    check(asset=='CTBUSDT','asset bridge unavailable');return cfg

def scale(cfg):return 1 if 'chain_id' in cfg else 100

def max_external(cfg):return 2**53-1 if 'chain_id' in cfg else MAX_MICRO

def prefix(cfg):
    if 'chain_id' in cfg:return b'CTB-EVM-ETH-BRIDGE-V1\0'+bytes.fromhex(network.GENESIS)+uint(cfg['chain_id'],32)+nonzero(cfg['vault'],20)
    return DOMAIN+bytes.fromhex(network.GENESIS)+nonzero(cfg['vault'],20)+bytes.fromhex(TOKEN)

def deposit_id(cfg,serial):return hashlib.sha256(prefix(cfg)+b'LOCK'+uint(serial,32)).hexdigest()

def deposit_message(cfg,event):
    amount_field,tx_field=('units','evm_txid') if 'chain_id' in cfg else ('micro_usdt','tron_txid')
    check(type(event) is dict and set(event)=={'serial','ctb_owner',amount_field,tx_field,'block_id'},'invalid deposit certificate')
    check(type(event[amount_field]) is int and 0<event[amount_field]<=max_external(cfg),'invalid deposit amount')
    return prefix(cfg)+b'DEPOSIT'+uint(event['serial'],32)+nonzero(event['ctb_owner'],32)+uint(event[amount_field],32)+nonzero(event[tx_field],32)+nonzero(event['block_id'],32)

def burn_id(cfg,recipient,nonce,quantity):
    check(type(quantity) is int and 0<quantity<=max_external(cfg)*scale(cfg) and quantity%scale(cfg)==0,'burn requires whole external atomic units')
    return hashlib.sha256(prefix(cfg)+b'BURN'+nonzero(recipient,20)+nonzero(nonce,32)+uint(quantity,32)).hexdigest()

def release_message(cfg,burn_txid,recipient,micro):
    check(type(micro) is int and 0<micro<=max_external(cfg),'invalid redemption amount')
    return prefix(cfg)+b'RELEASE'+nonzero(burn_txid,32)+nonzero(recipient,20)+uint(micro,32)

def attest(cfg,event,key):
    pub=tx.public_key(key).hex();check(pub in cfg['validators'],'validator not in immutable committee')
    r,s=utils.decode_dss_signature(key.sign(deposit_message(cfg,event),ec.ECDSA(hashes.SHA256())))
    return {'public_key':pub,'signature':utils.encode_dss_signature(r,min(s,tx.ORDER-s)).hex()}

def verify_quorum(cfg,event,signatures):
    check(len(cfg['validators'])==1 and cfg['threshold']==1,'single validator configuration required')
    msg=deposit_message(cfg,event);allowed=set(cfg['validators']);used=set()
    check(type(signatures) is list and len(signatures)==1,'insufficient bridge quorum')
    for row in signatures:
        check(type(row) is dict and set(row)=={'public_key','signature'},'bad bridge signature')
        pub=row['public_key'];check(type(pub) is str and pub in allowed and pub not in used,'duplicate or unknown bridge signer');used.add(pub)
        sig=row['signature'];check(type(sig) is str and 16<=len(sig)<=144,'invalid bridge signature length')
        der=tx.hexbytes(sig,len(sig)//2);r,s=utils.decode_dss_signature(der)
        check(0<r<tx.ORDER and 0<s<=tx.ORDER//2,'noncanonical bridge signature')
        try:ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256K1(),bytes.fromhex(pub)).verify(der,msg,ec.ECDSA(hashes.SHA256()))
        except InvalidSignature as e:raise ValueError('invalid bridge signature') from e
    return True

def validate(cfg,body,evidence,normal_owners,incoming,outgoing):
    """Called after all native input signatures are verified. Returns no external side effects."""
    asset=body['asset'];cfg=for_asset(cfg,asset)
    check(len(normal_owners)==1 and not any('pool' in x or 'order' in x for x in body['inputs']+body['outputs']),'bridge requires one normal funding wallet')
    signer=next(iter(normal_owners));qty=body['quantity']
    check(type(evidence) is dict,'bridge evidence required')
    check(incoming['CTB']>outgoing['CTB'],'positive CTB network fee required')
    if body['operation']=='issue':
        check(set(evidence)=={'event','signatures'},'deposit certificate required')
        ev=evidence['event'];verify_quorum(cfg,ev,evidence['signatures'])
        check(body['proof']==deposit_id(cfg,ev['serial']) and qty==ev['units' if 'chain_id' in cfg else 'micro_usdt']*scale(cfg),'deposit id or amount mismatch')
        check(set(incoming)=={'CTB'},'issue may only consume CTB fee inputs')
        expected=Counter({(ev['ctb_owner'],asset):qty})
        if outgoing['CTB']:expected[(signer,'CTB')]=outgoing['CTB']
    elif body['operation']=='burn':
        check(set(evidence)=={'recipient','nonce'},'redemption recipient required')
        check(evidence['recipient']!=cfg['vault'],'cannot redeem to vault')
        check(body['proof']==burn_id(cfg,evidence['recipient'],evidence['nonce'],qty),'redemption commitment mismatch')
        check(set(incoming)=={'CTB',asset} and incoming[asset]>=qty,'insufficient redemption balance')
        expected=Counter()
        if outgoing['CTB']:expected[(signer,'CTB')]=outgoing['CTB']
        if incoming[asset]>qty:expected[(signer,asset)]=incoming[asset]-qty
    else:raise ValueError('unsupported bridge operation')
    actual=Counter()
    for out in body['outputs']:actual[(out['owner'],out['asset'])]+=out['amount']
    check(actual==expected,'bridge payout or change mismatch')
    return True
