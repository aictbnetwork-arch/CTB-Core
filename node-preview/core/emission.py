"""CTB V7 proposal. Offline reference only; not activated consensus."""
from hashlib import sha256
from functools import lru_cache
UNIT=100_000_000
CAP=55_000_000*UNIT
RESERVE=30_000_000*UNIT
MAX=CAP+RESERVE
N=11_717_856
GROUP=1000
GENESIS=bytes.fromhex('009a0823e7d9e93fffb021a5c4b72246190d75862a9cd8af8918dafba8ec72a1')
WEIGHTS=(1,)*300+(4,)*300+(10,)*250+(20,)*100+(40,)*40+(60,)*9+(80,)

def cumulative(remaining,k):
    if type(remaining) is not int or not 0<=remaining<=CAP or type(k) is not int or not 0<=k<=N: raise ValueError('invalid input')
    return remaining*k*(2*N-k)//(N*N)

@lru_cache(maxsize=64)
def prefix(g):
    count=min(GROUP,N-g*GROUP)
    if not 1<=count<=GROUP: raise ValueError('invalid group')
    seed=b'CTB-V7-REWARD-SCHEDULE-V1\0'+GENESIS+g.to_bytes(8,'big')
    order=sorted(range(GROUP),key=lambda i:(sha256(seed+i.to_bytes(2,'big')).digest(),i))
    p=[0]
    for i in order[:count]: p.append(p[-1]+WEIGHTS[i])
    return tuple(p)

def reward(index,issued_before_fork):
    """Zero-based block index after upgrade. Excludes transaction fees."""
    if type(index) is not int or index<0 or type(issued_before_fork) is not int or not 0<=issued_before_fork<=CAP: raise ValueError('invalid input')
    if index>=N:return 0
    g,j=divmod(index,GROUP); start=g*GROUP; end=min(start+GROUP,N)
    r=CAP-issued_before_fork
    budget=cumulative(r,end)-cumulative(r,start)
    p=prefix(g)
    return budget*p[j+1]//p[-1]-budget*p[j]//p[-1]

if __name__=='__main__':
    for i in (0,1,999,1000,N//2,N-1,N): print(i,reward(i,0))
