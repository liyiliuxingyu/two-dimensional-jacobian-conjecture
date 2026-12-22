"""G1432--1435. Backward edge enumeration. No predetermined bound on A.
Each entry is an incoming x-degree and a tuple of (ell,R,K,L,multiplicities).
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd

def parts(n,top):
    if n==0:
        yield ()
    for i in range(min(n,top),0,-1):
        for end in parts(n-i,i):
            yield (i,)+end

@lru_cache(None)
def chains(d):
    # G251c. The incoming y-degree grows strictly in this recursion.
    found=set()
    for L in range(1,d):
        tails=[(a,()) for a in range(L) if a==0 or L-a>=2]+list(chains(L))
        for y,tail in tails:
            for h in range(2,d):
                if h*L==d:
                    continue
                x=d+F((y-L)*d*(h-1),h*L-d)
                if x.denominator>1 or x<=d or x<=y:
                    continue
                x=int(x)
                slope=F(d-L,x-y)
                k,r=slope.numerator,slope.denominator
                W=r*d-k*x
                if W<r or r<=k or (h-1)%k:
                    continue
                if tail and slope>=F(tail[0][2],tail[0][1]):
                    continue
                assert h*W==d*(r-k) and (d-L)%k==0
                for ms in parts((d-L)//k,d):
                    if k*len(ms)+1>h or any(h*m==d for m in ms):
                        continue
                    if not tail and max(ms)*h<d:
                        continue
                    if all(h*m%d==0 for m in (L,)+ms):
                        continue
                    found.add((x,((h,r,k,L,ms),)+tail))
    return tuple(sorted(found))

def by_level(B,cap,path):
    # Include every root multiplicity, even when its branch is not followed.
    d,old=B,B
    for h,r,k,L,ms in path:
        if old*h%d or B*h>(cap-B)*d:
            return False
        new=gcd(old,*ms)
        if new*h%d==0:
            return False
        d,old=L,new
    return True

def permitted(B,cap,path):
    d,old=B,B
    for h,r,k,L,ms in path:
        old=gcd(old,*ms)
        W=d*(r-k)//h
        for m in ms:
            if m*h<d:
                continue
            j=m*(r-k)-W
            if j<3:
                return False
            can_split=any(i*B<=(cap-B)*old and i*d>h*old
                          for i in range(1,old))
            if gcd(m,j)==1 or not can_split:
                u=5*m-1
                s=u//gcd(u,j)
                if j<=m or s not in (1,2,3):
                    return False
        d=L
    return True

if __name__=="__main__":
    cap=11
    rows=[]
    for B in range(6,10):
        a=chains(B)
        b=[(c,t) for c,t in a if by_level(B,cap,t)]
        ok=[(c,t) for c,t in b if permitted(B,cap,t)]
        print('B',B,'paths',len(a),'levels',len(b),'survivors',len(ok))
        for c,t in b:
            print(c,t,"keep" if (c,t) in ok else "drop")
        rows.extend((B,c,t) for c,t in ok)
    assert rows==[(7,35,((3,7,1,2,(5,)),))]
    print("One path before the test on the affine line.")
