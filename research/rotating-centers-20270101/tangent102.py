"""Exact checks of G6797--G6803 in a polynomial family and an integer model."""
from math import gcd, comb
from itertools import product
import sympy as S
A=S.symbols("A")
total=0
for d,h in product(range(2,11),range(2,10)):
    n=(h-1)*d+1
    # At t=1 set X=1+w^d, Z=w*L(w^d). W(w^d) is the reduced image equation.
    L=S.Poly(sum((-1)**i*S.Rational(comb(h-1,i),d*i+1)*A**i*(1+A)**(h-1-i)
                 for i in range(h)), A, domain=S.QQ)
    P=S.Poly(1+A,A,domain=S.QQ)
    W=(P-1)*L**d-L.LC()**d*P**n
    assert W.degree()==(d-1)*(h-1)
    assert W.nth(0)!=0 and W.gcd(W.diff()).degree()==0
    assert P*(L+(P-1)*d*L.diff())-n*(P-1)*L==1
    assert d*W.degree()==(d-1)*(n-1) and W.degree()==n-h
    assert gcd(d,n)==1
    total+=1
print("Local maps, residual equations, square-free orbit polynomials",total)
count=tested=0
for e,d,n in product(range(2,7),range(2,14),range(2,16)):
    if d%e or gcd(e,n)>1 or not d%n or not n%d:
        continue
    for l in range(1,10):
        if l*n%e!=1:
            continue
        for r in range(1,l+1):
            if l%r:
                continue
            for k in range(1,6):
                a0=r*k
                h=a0+1
                if gcd(h,r)>1 or h*d>=a0*(d+n):
                    continue
                m=a0//gcd(a0,d)
                b=d//gcd(a0,d)
                q=m*(d+n)-h*b # q=b*kappa
                assert q>0 and b*a0==m*d
                good=0
                for i,j in product(range(r),range(e)):
                    # theta^b=eta; theta has phase (i+r*z)/(r*b).
                    g=0
                    for z in range(b):
                        if (e*m*(i+r*z)-j*l*r*b)%(r*b*e)==0:
                            g+=1
                            assert (q*(i+r*z)*e-j*r*b+h*i*b*e)%(r*b*e)==0
                    assert g==int(i*m%r==0 and j*b%e==0)
                    tested+=1
                    good+=g
                assert good==gcd(r,m)*gcd(e,b)
                count+=1
print("Stabilizer tables and tested root pairs",count,tested)
