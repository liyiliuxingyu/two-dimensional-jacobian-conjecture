"""Weighted degree test for signed data, no plane realization claim."""
from collections import Counter
from fractions import Fraction
from math import gcd
from itertools import combinations_with_replacement

def profile(f,L,mu,s,j):
    v=len(mu)
    n=1+f*s
    M=L+f*sum(mu)
    if j*M%n:return
    W=j*M//n
    J=s*W
    J0=J-j*sum(mu)
    a=[J0]+[j*u-W for u in mu]
    if 0 in a:return
    lam=gcd(M,J,*mu)
    T=gcd(W,j*lam)
    e=W//T
    if e==1:return
    assert all(x%T==0 for x in a)
    pos=[x//T for x in a if x>0]
    neg=[-x//T for x in a if x<0]+[e]*(s-v)
    assert len(pos)+len(neg)==s+1
    assert sum(pos)==sum(neg)>0
    D=sum(pos)
    g=gcd(*pos,*neg)
    assert gcd(g,e)==1
    if s>v:assert g==1
    phi=gcd(J,M)
    d=T//lam
    r=phi//(lam*e)
    if s==v:
        b=gcd(*(abs(x-mu[0])//lam for x in mu))
        curve=gcd(abs(J0),abs(L-mu[0]),b*lam)//lam
        assert curve==g*gcd(b//g,r)
        assert curve==gcd(b,r*abs(j*mu[0]-W)//T)
        ph=[gcd(L,J0)]+[gcd(x,W)for x in mu]
        div=gcd(*(abs(x)//y for x,y in zip(a,ph)))
        assert div%curve==0 and (d*g)%div==0
    return pos,neg,D,g,e,lam,W

def search():
    count=Counter()
    example=None
    for f in range(1,7):
        for L in range(int(f==1),12):
            for v in range(1,4):
                for mu in combinations_with_replacement(range(1,7),v):
                    for s in range(v,v+4):
                        for j in range(1,19):
                            if gcd(j,f)>1:continue
                            r=profile(f,L,mu,s,j)
                            if r is None:continue
                            pos,neg,D,g,e,lam,W=r
                            if D<s:count['degree failure']+=1
                            elif D//g<s:
                                count['gcd failure']+=1
                                ex=(D,g,s,f,L,mu,j,e,lam,W,pos,neg)
                                if example is None or ex<example:example=ex
                            else:count['ODE admissible']+=1
    print("signed data:",sorted(count.items()))
    print("smallest gcd failure:",example)
def examples():
    for g in range(2,17):
        for e in range(2*g+1,2*g+21):
            if gcd(e,g)>1:continue
            pos,neg,D,d,*_=profile(1,e-g,(e-g,e+g,e+g),3,1)
            assert pos==neg==[g,g] and D>=3>D//d
    assert profile(1,3,(3,3,11),3,1)[:4]==([6],[2,2,2],6,2)
    # F = -5/6 X(X^3+1), H = X^11 (X^3+1)^3.
    assert [5*b-5*a for a,b in zip((1,4),(Fraction(11,5),Fraction(20,5)))]==[6,0]
    for r in range(2,25):
        for e in range(2,25):
            f,L=r-1,r*(e-1)+1
            pos,neg,D,g,*_=profile(f,L,(1,),1,r)
            assert pos==neg==[e-1] and D==g==e-1
            assert L+f==r*e and L-e==f*(e-1)
            assert gcd(r*(e-1),L-1)==r*g
    print("signed examples and 529 one-orbit identities: OK")

if __name__=="__main__":
    examples()
    search()
