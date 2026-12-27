"""Exact arithmetic for the projection bounds, cyclic covers and multiplicities."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd

def divisors(v):
    return [i for i in range(1, v+1) if v % i == 0]

def rows(p,q,m):
    for delta in divisors(gcd(p*q,(p+q)*m-1)):
        for x in range(m+1):
            for y in range(m-x+1):
                a,rx=divmod(q*m-x,delta)
                b,ry=divmod(p*m-y,delta)
                if not (rx or ry):
                    yield m,delta,x,y,a,b,p*q*m//delta

def direct_table(p,q):
    result=set()
    for m in range(1,13):
        for a in (1,2):
            d,r=divmod(q*m-1,a)
            if not r and p%d==0:
                result.add((m,d,1,0,a,m*p//d,p*q*m//d))
    for m,a in ((1,1),(1,2),(2,2)):
        d,r=divmod(q*m,a)
        if not r and (p*m-1)%d==0:
            result.add((m,d,0,1,a,(p*m-1)//d,p*q*m//d))
    return result

counts=Counter()
examples={}
for q in range(3,20):
    for p in range(q+1,76):
        if gcd(p,q)>1:
            continue
        small=[]
        for m in range(1,13):
            for row in rows(p,q,m):
                _,d,x,y,a,b,n=row
                assert gcd(d,m)==1 and (x+y-1)%d==0
                counts["local"]+=1
                if a>=q and b>=p:
                    continue
                # Every root is shared in the low-degree regime.
                if x+y==0:
                    continue
                assert x+y==1 and d>=m
                if a<=2:
                    small.append(row)
                counts["low"]+=1
        assert set(small)==direct_table(p,q)
        counts["parameter_pairs"]+=1
        for row in small:
            m,d,x,y,a,b,n=row
            kind=(a,x,m if not x else 0)
            examples.setdefault(kind,(q,p,row))
            counts["table"]+=1
        for bundle in [(row,) for row in small if row[4]==2]+list(
                combinations_with_replacement([r for r in small if r[4]==1],2)):
            n=sum(r[-1] for r in bundle)
            a=sum(r[4] for r in bundle)
            b=sum(r[5] for r in bundle)
            assert a==2 and n<=p*q
            assert n-p*a==sum(p//r[1] for r in bundle if r[2])
            assert n-q*b==sum(q//r[1] for r in bundle if r[3])
            if n<p*q:
                assert n//p==a and n//q==b
            else:
                assert q==3 and a==q-1 and b==p and n//p==a+1
            counts["bundles"]+=1
            if n==p*q:
                assert all(r[0]==r[2]==1 for r in bundle)
                counts["upper_equality"]+=1

for p in range(3,34):
    for q in range(2,p):
        if gcd(p,q)>1:
            continue
        for n in range(1,p*q+1):
            for a in range((n*(q-1)+p*q-1)//(p*q),n//p+1):
                for b in range((n*(p-1)+p*q-1)//(p*q),n//q+1):
                    if q*(n-p*a)+p*(n-q*b)>n:
                        continue
                    for x in range(a,n//p+1):
                        for y in range(b,n//q+1):
                            if x<q or y<p:
                                assert (a,b)==(x,y)
                                counts["saturation"]+=1

# Synthetic groups in one class, with all conjugates counted.
# This tests the weighted counting formula only.
for h in range(1,8):
    for m in range(1,9):
        for q in range(3,10):
            d=m*q-1
            p=2*d
            if gcd(q,p)>1:
                continue
            for c in range(1,5):
                r=(p+q)*h*c+1
                lam=F(h*c,r*d)
                assert 0<lam<1/(F(p+q))
                R=lam.denominator
                fibers=r*p*q*m*(R*lam)
                n=p*q*m//d
                assert fibers==R*h*c*n
                assert r*d*lam/h==c
                counts["weighted"]+=1

assert len(examples)==5
for key,value in sorted(examples.items()):
    print("type",key,"example (q,p,row)",value)
print("row = (m, delta, s_Phi, s_Psi, a, b, N)")
print(sorted(counts.items()))
print("Numerical identities and table only. No existence test.")
