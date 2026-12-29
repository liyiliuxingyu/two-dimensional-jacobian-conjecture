"""G3608. All f=2 profiles after the integer bound, and genus of pairs."""
from fractions import Fraction as Q
from math import gcd
from itertools import product

def pairs(lengths):
    # On unequal cycles all pairs are allowed. On a single l-cycle,
    # the diagonal must remove one orbit from the l product orbits.
    return sum(gcd(x,y) for x,y in product(lengths,repeat=2))-len(lengths)

def typ(n,d):
    return (d,)*(n//d)+((n%d,) if n%d else ())

rows=[]
for q in (2,3):
    for p in range(q+1,6):
        if gcd(p,q)>1 or p*(q-1)>=3*q:
            continue
        J=p*q-p-q
        for h in range(1,p+1):
            m,r=divmod(2*h-1,J)
            if r or not ((q%h==0 and (p*m-1)%h==0)
                         or (p%h==0 and (q*m-1)%h==0)):
                continue
            n=p*q*m//h
            u=n-2
            assert h*u==(p+q)*m-1
            mu=1-Q(1,p)-Q(1,q)-Q(1,u)
            print((p,q,m,h,n,u),"mu",mu)
            if mu<=0:
                continue
            x,y,z=typ(n,q),typ(n,p),(u,1,1)
            assert len(x)+len(y)+len(z)==n+2
            extra=sum(v-1 for T in (x,y) if 1 in T for v in T)
            chi=n*(n-1)-sum(pairs(T) for T in (x,y,z))
            assert chi>=-2*(n-1)+2*(u-1)+extra>=0
            assert chi%2==0
            print(" extra",extra,"pair genus",(2+chi)//2)
            rows.append((p,q,m,h,n,u))
assert rows==[(3,2,3,2,9,7),(3,2,5,3,10,8),(5,2,3,5,6,4)]
