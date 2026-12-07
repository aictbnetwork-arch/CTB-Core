"""Offline UTXO transfer reference. No networking, mining, persistence, or mainnet."""
import hashlib,json
from cryptography.hazmat.primitives.asymmetric import ec,utils
from cryptography.hazmat.primitives import hashes,serialization
from consensus_policy import MAX_SUPPLY
LEGACY_DOMAIN=b'CTB-MAINNET-CANDIDATE-TX-V1\0'
DOMAIN=b'CTB-MAINNET-TX-V1\0'
ORDER=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141

def owner(pub):return hashlib.sha256(pub).hexdigest()
def public_key(key):return key.public_key().public_bytes(serialization.Encoding.X962,serialization.PublicFormat.CompressedPoint)
def hexbytes(value,length):
    if type(value) is not str or len(value)!=length*2 or value.lower()!=value:raise ValueError('bad hex')
    data=bytes.fromhex(value)
    if len(data)!=length or data.hex()!=value:raise ValueError('bad hex')
    return data

def canonical(tx, domain=DOMAIN):
    if type(tx) is not dict or set(tx)!={'inputs','outputs'}:raise ValueError('bad transaction')
    ins,outs=tx['inputs'],tx['outputs']
    if type(ins) is not list or type(outs) is not list or not 1<=len(ins)<=128 or not 1<=len(outs)<=128:raise ValueError('bad count')
    seen=set();total=0
    for x in ins:
        if type(x) is not dict or set(x)!={'txid','index','public_key'}:raise ValueError('bad input')
        hexbytes(x['txid'],32);p=hexbytes(x['public_key'],33)
        if p[0] not in (2,3) or type(x['index']) is not int or not 0<=x['index']<128:raise ValueError('bad input')
        k=(x['txid'],x['index'])
        if k in seen:raise ValueError('duplicate input')
        seen.add(k)
    for x in outs:
        if type(x) is not dict or set(x)!={'owner','amount'} or hexbytes(x['owner'],32)==bytes(32) or type(x['amount']) is not int or not 0<x['amount']<=MAX_SUPPLY:raise ValueError('bad output')
        total+=x['amount']
    if total>MAX_SUPPLY:raise ValueError('excess output')
    return domain+json.dumps(tx,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode('ascii')

def signing_message(tx,index):return canonical(tx)+index.to_bytes(4,'big')
def sign(tx,index,key):
    if not 0<=index<len(tx['inputs']) or public_key(key).hex()!=tx['inputs'][index]['public_key']:raise ValueError('wrong signing key')
    r,s=utils.decode_dss_signature(key.sign(signing_message(tx,index),ec.ECDSA(hashes.SHA256())))
    return utils.encode_dss_signature(r,min(s,ORDER-s)).hex()

def validate_and_apply(tx,signatures,utxos,domain=DOMAIN):
    """Return a new UTXO mapping and fee. UTXO mapping must already be trusted/validated.
    No coinbase, maturity or block state implemented. No changes on failure."""
    raw=canonical(tx,domain)
    if type(signatures) is not list or len(signatures)!=len(tx['inputs']):raise ValueError('missing signatures')
    total=0;used=[]
    for i,x in enumerate(tx['inputs']):
        k=(x['txid'],x['index']);prev=utxos.get(k)
        if prev is None:raise ValueError('missing or spent input')
        if prev.get('asset','CTB')!='CTB':raise ValueError('legacy transaction cannot spend non-native assets')
        pub=hexbytes(x['public_key'],33)
        if prev['owner']!=owner(pub) or type(prev['amount']) is not int or not 0<prev['amount']<=MAX_SUPPLY:raise ValueError('invalid owner or amount')
        sig=signatures[i]
        if type(sig) is not str or not 16<=len(sig)<=144:raise ValueError('invalid signature')
        der=hexbytes(sig,len(sig)//2);r,s=utils.decode_dss_signature(der)
        if not 0<r<ORDER or not 0<s<=ORDER//2:raise ValueError('noncanonical signature')
        ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256K1(),pub).verify(der,raw+i.to_bytes(4,'big'),ec.ECDSA(hashes.SHA256()))
        total+=prev['amount'];used.append(k)
    outgoing=sum(x['amount'] for x in tx['outputs'])
    if not outgoing<=total<=MAX_SUPPLY:raise ValueError('overspend')
    txid=hashlib.sha256(raw).hexdigest();new=dict(utxos)
    for k in used:del new[k]
    for i,out in enumerate(tx['outputs']):
        if (txid,i) in new:raise ValueError('duplicate transaction')
        new[(txid,i)]=dict(out)
    return new,total-outgoing,txid
