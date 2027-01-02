"""Independent finite tests of the outer translation and inner rotation.
This script uses model permutations, with parameters of G3653-55.
It does not construct polynomial maps or verify any analytic input.
"""
from math import gcd

def cases():
    for p in range(3, 10):
        for q in range(2, p):
            if gcd(p,q) != 1:
                continue
            for m in range(1, 11):
                for h in range(1,p+1):
                    if not ((p%h==0 and (q*m-1)%h==0)
                            or (q%h==0 and (p*m-1)%h==0)):
                        continue
                    for r in range(1, 10):
                        if gcd(r,h)==1:
                            yield p,q,m,h,r

def power(sigma, k):
    n=len(sigma)
    if k<0:
        inv=[None]*n
        for i,j in enumerate(sigma):
            inv[j]=i
        sigma=inv
        k=-k
    tau=list(range(n))
    while k:
        if k&1:
            tau=[sigma[x] for x in tau]
        sigma=[sigma[x] for x in sigma]
        k//=2
    return tau

def test(p,q,m,h,r):
    P=p+q
    u=(P*m-1)//h
    s=u*r
    N=p*q*m*r//h
    assert 0<m<s<N and P*N-p*q*s==p*q*r//h
    shift=m*pow(h,-1,r)%r
    bottom=[]
    boundary=[]
    for x in range(s):
        i,j=divmod(x,r)
        bottom.append(i*r+(j+1)%r)
        boundary.append(((i+1)%u)*r+(j+shift*(i==u-1))%r)
    assert power(boundary,P*m-1)==power(bottom,m)
    back=power(bottom,-1)
    J=[back[x] for x in power(boundary,P)]
    assert power(J,m)==boundary
    current=0
    seen=set()
    while current not in seen:
        seen.add(current)
        current=J[current]
    assert current==0 and len(seen)==s
    assert power(J,m+s)==boundary
    assert power(J,m-1)!=boundary
    return s

def test_blocks():
    count=0
    for B in range(2,80):
        for u in range(1,B):
            if gcd(u,B)!=1:
                continue
            C=pow(u,-1,B)
            ok=[m for m in range(B) if (C*m-1)%B==0]
            assert ok==[u]
            count+=1
    return count

if __name__=="__main__":
    lengths=[test(*c) for c in cases()]
    print("outer models",len(lengths),"tested active labels",sum(lengths))
    print("max J length",max(lengths),"inverse classes",test_blocks())
    print("outer return, powers and uniqueness: PASS (finite model tests)")
