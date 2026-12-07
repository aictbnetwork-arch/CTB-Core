"""Deterministic, keyless CTB liquidity covenant. No external custody or price oracle."""
import hashlib
from collections import Counter
import network
OWNER=hashlib.sha256(b'CTB-PROTOCOL-LIQUIDITY-V1\0'+bytes.fromhex(network.GENESIS)).hexdigest()
FEE_BPS=25

def inventory_keys(utxos,assets):
    return {k for k,v in utxos.items() if v['owner']==OWNER and v.get('asset','CTB') in assets}

def quote(reserve_in,reserve_out,quantity):
    if any(type(x) is not int or x<=0 for x in (reserve_in,reserve_out,quantity)):
        raise ValueError('empty pool or invalid quantity')
    net=quantity*(10000-FEE_BPS)
    return reserve_out*net//(reserve_in*10000+net)

def validate(body,pool_inputs,pool_before,normal_owners,signers,incoming,outgoing,all_pool_keys):
    """Only exact invariant-preserving swaps or pure UTXO consolidation are legal."""
    if body['operation']!='transfer' or len(normal_owners)!=1 or signers!=normal_owners:
        raise ValueError('pool transaction requires one funding signer')
    who=next(iter(signers))
    if any('order' in x for x in body['inputs']+body['outputs']):raise ValueError('pool and orders cannot mix')
    pool_after=Counter();count=0
    for x in body['outputs']:
        if x['owner']==OWNER:
            pool_after[x['asset']]+=x['amount'];count+=1
        elif x['owner']!=who:raise ValueError('pool proceeds must go to funding signer')
    if set(pool_after)!=set(pool_before) or count!=len(pool_before):raise ValueError('one reserve output per asset required')
    if incoming['CTB']-outgoing['CTB']<=0:raise ValueError('positive native network fee required')
    if len(pool_before)==1:
        if len(pool_inputs)<2 or pool_after!=pool_before:raise ValueError('invalid consolidation')
        return
    if len(pool_before)!=2 or pool_inputs!=all_pool_keys:raise ValueError('swap requires all reserves of both assets')
    up=[x for x in pool_before if pool_after[x]>pool_before[x]]
    down=[x for x in pool_before if pool_after[x]<pool_before[x]]
    if len(up)!=1 or len(down)!=1:raise ValueError('one asset in and one asset out required')
    a,b=up[0],down[0];q=pool_after[a]-pool_before[a];out=pool_before[b]-pool_after[b]
    if out!=quote(pool_before[a],pool_before[b],q) or out<=0:raise ValueError('pool price invariant')
    if pool_after[a]*pool_after[b]<pool_before[a]*pool_before[b]:raise ValueError('pool invariant decreased')

# Network fee is fixed for automated pool fills. It is never paid out to the
# relay identity. For native pairs, the fee is bounded by the trade's own spread.
AUTO_FEE=10_000

def order_outputs(order,reserve,signer,fee_inputs=0):
    """Full fill against real inventory, at the pool price or better than limit.
    Non-native pairs require a permissionless relayer to pay the native fee.
    Native pairs can pay from the trade itself; no custody key or funded bot.
    """
    sell,buy,q=order['sell'],order['buy'],order['quantity']
    if order.get('fee_owner')!=OWNER or order.get('fee_bps')!=FEE_BPS or set(reserve)!={sell,buy}:
        raise ValueError('invalid pool order')
    if type(fee_inputs) is not int or fee_inputs<0:raise ValueError('invalid fee sponsor')
    net_in=q
    if fee_inputs:
        if fee_inputs<AUTO_FEE:raise ValueError('insufficient relay fee')
    elif sell=='CTB':
        if q*FEE_BPS//10000<AUTO_FEE:raise ValueError('trade too small to sponsor fee')
        net_in-=AUTO_FEE
    elif buy!='CTB':raise ValueError('non-native pair requires native fee sponsor')
    gross=quote(reserve[sell],reserve[buy],net_in)
    if gross<order['price_total'] or gross<=0:raise ValueError('pool price below limit')
    commission=gross*FEE_BPS//10000
    if not fee_inputs and buy=='CTB' and commission<AUTO_FEE:raise ValueError('commission too small to sponsor fee')
    after_sell=reserve[sell]+net_in
    after_buy=reserve[buy]-gross+commission-(AUTO_FEE if not fee_inputs and buy=='CTB' else 0)
    if after_sell*after_buy<reserve[sell]*reserve[buy]:raise ValueError('pool invariant decreased')
    result=[dict(owner=OWNER,asset=sell,amount=after_sell),dict(owner=OWNER,asset=buy,amount=after_buy),dict(owner=order['maker'],asset=buy,amount=gross-commission)]
    if fee_inputs>AUTO_FEE:result.append(dict(owner=signer,asset='CTB',amount=fee_inputs-AUTO_FEE))
    return result

def validate_order(body,order_signers,pool_inputs,pool_before,normal_owners,normal_amounts,pool_signers,incoming,outgoing,all_pool_keys):
    if body['operation']!='transfer' or len(order_signers)!=1 or any('order' in x for x in body['outputs']):raise ValueError('one pool order required')
    order,signer=order_signers[0]
    if pool_signers!={signer} or signer==order['maker'] or normal_owners not in (set(),{signer}):raise ValueError('independent relay required')
    if pool_inputs!=all_pool_keys or set(pool_before)!={order['sell'],order['buy']}:raise ValueError('pool order requires all pair reserves')
    if set(normal_amounts)-{'CTB'}:raise ValueError('only native fee sponsor allowed')
    expected=order_outputs(order,pool_before,signer,normal_amounts['CTB'])
    def totals(rows):
        result=Counter()
        for x in rows:result[(x['owner'],x['asset'])]+=x['amount']
        return result
    if totals(body['outputs'])!=totals(expected) or len(body['outputs'])!=len(expected):raise ValueError('invalid pool order payouts')
    if incoming['CTB']-outgoing['CTB']!=AUTO_FEE:raise ValueError('invalid pool order network fee')
