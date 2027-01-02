"""Arithmetic and finite permutations for G6173-83, no existence claim."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

def splits(k):
    if k==0:
        yield ()
    for c in range(1,k+1):
        for rest in splits(k-c):
            yield (c,)+rest

def test(M,s,p,q,k,parts,lifts):
    P=p+q
    F=P*M-p*q*s
    m=M//F
    assert M==F*m and 0<m<s<M
    N=k*M
    ns=[c*s for c in parts]
    us=[m+s*z for z in lifts]
    H=sum(n*u for n,u in zip(ns,us))
    # A single global equivariant map on a disjoint union of cycles.
    multiplicity=[0]*s
    for n,u in zip(ns,us):
        for x in range(n):
            multiplicity[x%s]+=1
            assert ((x+1)%n)%s==((x%s)+1)%s
            assert ((x+u)%n)%s==((x%s)+m)%s
    assert multiplicity==[k]*s
    gap=s*s*sum(c*z for c,z in zip(parts,lifts))
    assert H==k*m*s+gap
    W=P*H*H
    I=(p*q-P)*H*H
    projection=Q(I,N)-(Q(1,k*s)-Q(1,N))*W
    square=-sum(n*n*Q(u,n) for n,u in zip(ns,us))
    assert square==-H
    assert projection==-Q(H*H,k*m*s)
    assert projection<=square
    assert (projection==square)==(gap==0)
    return gap==0

def boxes():
    for p in range(3,7):
        for q in range(2,p):
            if gcd(p,q)>1:
                continue
            for r,m in product(range(1,3),range(1,4)):
                for h in range(1,p+1):
                    if gcd(h,r)>1:
                        continue
                    if not ((p%h==0 and (q*m-1)%h==0) or
                            (q%h==0 and (p*m-1)%h==0)):
                        continue
                    yield p*q*r*m//h,r*((p+q)*m-1)//h,p,q

if __name__=="__main__":
    total=tie=0
    for box in boxes():
        for k in range(1,5):
            for parts in splits(k):
                for lifts in product(range(2),repeat=len(parts)):
                    total+=1
                    tie+=int(test(*box,k,parts,lifts))
    print("model families",len(list(boxes())),"tests",total)
    print("equality before strictness",tie,"reversed bound",total-tie)
    print("equivariance, fiber sizes, powers and projection: PASS")
