"""Necessary first split tests for B=6 in G800--802.
We assume all heavy orbits are terminal, as proved separately.
"""
from collections import Counter
from fractions import Fraction as F

from math import gcd


def partitions(n, lo, slots):
    if n == 0:
        yield ()
    elif slots:
        for k in range(lo, n+1):
            for rest in partitions(n-k, k, slots-1):
                yield (k, *rest)


def orbits(ks, d):
    # Each entry retains the multiplicity and the orbit length.
    mult = Counter(ks)
    ex = [k for k in mult if mult[k] % d]
    if len(ex) > 1 or (ex and mult[ex[0]] % d != 1):
        return []
    return [(k, 1) for k in ex] + [(k, d) for k, a in mult.items()
                                    for _ in range(a//d)]




def direct():
    B=6
    for ell in range(2,B):
        for H in range(1,ell+1):
            if ell%H or B%H: continue
            # An ordinary orbit has I=k. Derive J without using G782.
            js=set()
            for k in range(1,3):
                for d in range(1,ell):
                    if k*ell>=B or (ell-1)%d:continue
                    j=F(k*B*(ell-1),d*(B-ell*k))
                    if j.denominator>1 or H*int(j)%B:continue
                    if H==1 and j<12:continue
                    js.add(int(j))
            for j in sorted(js):
                rho=F(j,ell-1)
                s=-F(ell*rho,B)
                d=s.denominator
                assert (ell-1)%d==0
                for ks in partitions(B,1,ell):
                    if len(ks)<2 or ell*ks[0]>=B or ell*ks[-1]<=B:continue
                    if any(ell*k==B for k in ks):continue
                    ops=orbits(ks,d)
                    if not ops:continue
                    signs=[(-f*(rho+k*s),k,f) for k,f in ops]
                    if any(t.denominator>1 for t,k,f in signs):continue
                    light=tuple((k,f,-int(t)) for t,k,f in signs if t<0)
                    heavy=tuple((k,f,int(t)) for t,k,f in signs if t>0)
                    if not any(t==k for k,f,t in light):continue
                    if any(t<=k for k,f,t in heavy):continue
                    assert sum(t for k,f,t in heavy)<j
                    assert sum(k*f for k,f,t in light+heavy)==B
                    yield H,ell,j,light,heavy


def terminal(n, J):
    # h=(Sn-1)/d must be prime to n and divide J.
    for h in range(n+1, J+1):
        if J%h or gcd(h,n) != 1:
            continue
        for a in range(1, (h-1)//n+1):
            yield ("p" if h<2*a*n else "q", a, h, J//h)


def lines(n, J):
    # A p - B q = b with positive A,B and gcd(A,B,b)=1.
    for mode, a, h, _ in terminal(n, J):
        x, y, g = h-a*n, a*n, gcd(h,a)
        yield (x//g,y//g,-a//g) if mode=="p" else (y//g,x//g,a//g)


def tests():
    found=[]
    for H,ell,j,light,heavy in direct():
        if any(not list(terminal(k,t)) for k,_,t in heavy):continue
        assert len(heavy)==1
        k,f,t=heavy[0]
        assert f==1 and all(a==i==1 and b==(2 if j==12 else 1) for a,b,i in light)
        for u,v in zip(terminal(k,t),lines(k,t)):
            found.append((H,j,k,*v))
            print((H,ell,j),light,heavy,u,v)
    assert sorted(found)==[(1,12,4,3,4,-1),(1,24,4,3,4,-1),
                           (1,24,5,4,15,-3),(1,24,5,5,14,1),(1,24,5,9,10,-2),
                           (2,9,4,1,4,-1),(2,9,5,2,5,-1)]
    print('Lines',len(found))


if __name__=="__main__":
    assert __debug__
    tests()
