"""All q=2, p>=5 local lists up to B=9. A separate test for p=3 and m<=15."""
from pathlib import Path
from math import gcd
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent / "heights-20261222"))
from height41 import allow, terminal
from limit41 import chains, by_level, permitted
from roots42 import possible


def local(B):
    for a,t in chains(B):
        d = g = B
        row = []
        for h,r,k,L,ms in t:
            if g*h % d:
                break
            g = gcd(g,*ms)
            if g*h % d == 0:
                break
            W,rem = divmod(d*(r-k),h)
            assert not rem
            for m in ms:
                if h*m > d:
                    row.append((m,m*(r-k)-W,r-k,g))
            d = L
        else:
            assert row
            if min(x[1] for x in row) >= 3:
                yield a,t,row


def test(row,p):
    return all(allow(m,j,w,p,2) and (g>1 or terminal(m,j,w,p,2))
               for m,j,w,g in row)


early = []
for B in range(4,10):
    rows = list(local(B))
    ok = []
    for a,t,row in rows:
        mx = min(2*j for m,j,w,g in row)
        for p in range(5,mx,2):
            if test(row,p):
                ok.append((B,a,p,t))
    print("B",B,"paths",len(chains(B)),"local",len(rows),"kept",len(ok))
    for e in ok:
        print(*e)
    if B <= 7:
        early.extend(ok)

assert early == [
    (6,15,7,((4,3,1,1,(4,1)),)),
    (7,21,5,((5,7,2,1,(3,)),)),
    (7,35,5,((3,7,1,2,(3,2)),)),
    (7,35,7,((3,7,1,2,(4,1)),)),
    (7,35,27,((3,7,1,2,(5,)),)),
]
print("Separate test for (p,q)=(3,2)")
for cap in range(13,16):
    rows = []
    for B in range(10,cap-1):
        a = chains(B)
        x = [(b,t) for b,t in a if by_level(B,cap,t)]
        y = [(b,t) for b,t in x if permitted(B,cap,t) and possible(B,t)]
        print("B",B,len(a),"cap",cap,len(x),len(y))
        for b,t in y:
            print(b,t)
            rows.append((B,b,t))
    assert rows == ([(10,40,((4,5,1,2,(6,2)),))] if cap == 15 else []) + (
        [(11,33,((3,4,1,3,(8,)),))] if cap >= 14 else [])
print("All exact checks passed.")
