"""Start from prohibited residues, and pull back by the row multipliers."""
from hashlib import sha256
from math import gcd
from sympy import primerange
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def check(p,q):
    h=p*q
    M=q**2
    s=1+h//2
    # Boolean sets for the residue, independent of which E gave it.
    units=np.ones(M,dtype=np.bool_)
    units[::q]=False
    bad=units.copy()
    bad[:h]=False
    bad[h:2*h:p]=False
    first=int(bad.sum())
    twos={pow(a,-1,M) for a in range(1,min(p-1,s//(p+1))+1)}
    rest=units & ~bad
    t1=int(rest.sum())
    rest[list(twos)]=False
    later=int(rest.sum())
    assert first+t1==q*(q-1)
    high=np.flatnonzero(bad).astype(np.int64)
    # Invert the row and remove the entire corresponding set of E.
    for n in [s,2,3,4,5]:
        assert gcd(n,h)==1
        rest[(high*pow(n,-1,M))%M]=False
    left=list(map(int,np.flatnonzero(rest)))
    count=len(left)
    # Descend from the end of the row range, using subtraction for each step.
    for a in left:
        j=(s*a)%M
        for n in range(s-1,1,-1):
            j-=a
            if j<0:
                j+=M
            if bad[j] and gcd(n,h)==1:
                break
        else:
            raise AssertionError((p,q,a))
    return first,t1-later,later,count


pairs=units=tail=0
trace=sha256()
for p in primerange(7,79):
    for q in primerange(p+1,8*p):
        a,b,c,left=check(p,q)
        pairs+=1
        units+=a+b+c
        tail+=left
        trace.update(f"{p} {q} {a} {b} {c}\n".encode())
print("pairs and all units",pairs,units)
print("remaining before reverse scan",tail)
print("checksum",trace.hexdigest())
