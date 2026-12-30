"""Test the intersection-only formula on exact rank-one germs with a nonconstant unit."""
from itertools import product
from collections import Counter
from math import gcd,comb
from sympy import symbols, Poly, resultant, expand, diff, discriminant

v,x,s,z=symbols("v x s z")
def val(P):
    return min(a for (a,) in Poly(P,s).monoms())

def cycles(d,t):
    left=set(range(d))
    out=[]
    while left:
        i=min(left)
        j=i
        k=0
        while j in left:
            left.remove(j)
            k+=1
            j=(j+t)%d
        assert j==i
        out.append(k)
    return out

def formula(e,m,r,I):
    p=e-1
    n=p*m+1
    if I<n*r:
        assert I%m==0
        return n-gcd(n,I//m)
    if I==n*r:
        return p*(m-gcd(m,r))
    assert r%m==0
    return e-gcd(e,I-n*r)

tested=Counter()
discs=0
for m,e in product(range(1,6),range(2,6)):
    p=e-1
    n=m*p+1
    f=expand(sum((-1)**i*comb(p,i)*x**(p-i)*
        ((1+3*x)*v**(m*i+1)/(m*i+1)+2*v**(m*i+2)/(m*i+2)) for i in range(e)))
    assert expand(diff(f,v)-(x-v**m)**p*(1+3*x+2*v))==0
    H=Poly(sum((-1)**i*comb(p,i)*z**(m*i+1)/(m*i+1) for i in range(e)),z)
    C=H.eval(1)
    assert C>0 and H.gcd(H.diff()).degree()==0
    assert (H-Poly(C,z)).gcd(H.diff())==Poly((z-1)**p,z,domain="QQ")
    assert H.degree()==n
    tests=[]
    for r in (1,2,3,4):
        for L in sorted({r, (n*r-1)//m}):
            tests.append(('low',r,s**L+2*s**(L+1),cycles(n,L)))
        tests.append(('zero',r,s**(n*r//m+1),[1]+cycles(m,r)*p))
    for d in (1,2):
        r=m*d
        base=f.subs({x:s**r,v:s**d}).expand()
        assert val(base)==n*d
        tests.append(('regular',r,2*C*s**(n*d),[1]*n))
        for h in (1,2,3,e,2*e+1):
            tests.append(('heavy',r,base+s**(n*d+h),[1]*(n-e)+cycles(e,h)))
    for name,r,Y,word in tests:
        # The other root from W=0 is away from v=0; it does not contribute.
        P=f.subs(x,s**r)-Y
        I=val(resultant(v**m-s**r,P,v))
        assert sum(word)==n
        R=formula(e,m,r,I)
        assert R==sum(j-1 for j in word)
        assert 0<=R<n and (R-p*I)%2==0
        if m<=3 and e<=3:
            assert val(discriminant(P,v))==p*I
            discs+=1
        tested[name]+=1
print("unit 1+3x+2v, m=1..5, e=2..5")
print("intersection resultants vs lifted cycles",dict(sorted(tested.items())))
print("discriminant orders",discs)
print("all branch degrees, bounds and parities matched")
