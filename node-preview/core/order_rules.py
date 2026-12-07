"""Full-fill UTXO limit orders. Commitment locks assets until fill or maker cancellation."""
import hashlib,json
import tx
DOMAIN=b'CTB-ORDER-LOCK-V1\0'

def lock(order,assets,limit):
    if type(order) is not dict or set(order) not in ({'maker','sell','quantity','buy','price_total','nonce'}, {'maker','sell','quantity','buy','price_total','nonce','fee_bps','fee_owner'}):
        raise ValueError('bad order fields')
    if tx.hexbytes(order['maker'],32)==bytes(32):raise ValueError('bad maker')
    tx.hexbytes(order['nonce'],32)
    if order['sell'] not in assets or order['buy'] not in assets or order['sell']==order['buy']:
        raise ValueError('bad pair')
    for k in ('quantity','price_total'):
        if type(order[k]) is not int or not 0<order[k]<=limit:raise ValueError('bad order quantity')
    if 'fee_bps' in order:
        if type(order['fee_bps']) is not int or not 1<=order['fee_bps']<=100:raise ValueError('fee rate')
        if tx.hexbytes(order['fee_owner'],32)==bytes(32) or order['fee_owner']==order['maker']:raise ValueError('fee owner')
    return hashlib.sha256(DOMAIN+json.dumps(order,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode('ascii')).hexdigest()


def payout(order,gross):
    if gross<order['price_total']:raise ValueError('limit not met')
    fee=gross*order.get('fee_bps',0)//10000
    outputs=[dict(owner=order['maker'],asset=order['buy'],amount=gross-fee)]
    if fee:outputs.append(dict(owner=order['fee_owner'],asset=order['buy'],amount=fee))
    return outputs

def compatible(a,b):
    return a['maker']!=b['maker'] and a['sell']==b['buy'] and a['buy']==b['sell'] and a['quantity']>=b['price_total'] and b['quantity']>=a['price_total']


def partial_fill(left,right):
    """Deterministic exact-price lots; never round a maker's minimum down.
    Returns amounts sold by left/right. Older order sets execution price.
    Full-fill legacy semantics preserved. Non-divisible dust remains open.
    """
    from math import gcd
    if left['maker']==right['maker'] or left['sell']!=right['buy'] or left['buy']!=right['sell']:
        raise ValueError('bad pair')
    if compatible(left,right):return left['quantity'],right['quantity']
    lq,lp=left['quantity'],left['price_total'];rq,rp=right['quantity'],right['price_total']
    if lp*rp>lq*rq:raise ValueError('limits do not cross')
    g=gcd(lq,lp);x,y=lq//g,lp//g
    lots=min(lq//x,rq//y)
    if not lots:raise ValueError('no exact price lot')
    return x*lots,y*lots


def matched_outputs(left,right,assets,limit):
    x,y=partial_fill(left,right)
    out=[]
    for order,sold,gross in ((left,x,y),(right,y,x)):
        q,p=order['quantity'],order['price_total']
        if not 0<sold<=q or gross*q<sold*p:raise ValueError('partial limit violated')
        fee=gross*order.get('fee_bps',0)//10000
        out.append(dict(owner=order['maker'],asset=order['buy'],amount=gross-fee))
        if fee:out.append(dict(owner=order['fee_owner'],asset=order['buy'],amount=fee))
        if sold<q:
            remain=q-sold
            rest=dict(order,quantity=remain,price_total=(p*remain+q-1)//q)
            out.append(dict(owner=lock(rest,assets,limit),asset=rest['sell'],amount=remain,order=rest))
    return out


def can_match(left,right):
    try:partial_fill(left,right);return True
    except ValueError:return False
