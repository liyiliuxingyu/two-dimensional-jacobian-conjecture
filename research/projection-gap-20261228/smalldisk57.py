"""Exact lattice and pole checks for G3102--3110."""
from collections import Counter
from math import gcd

def ceil(a,b):
    return -((-a)//b)

c=Counter()
for W in (3,6):
    for q in range(2,201):
        for d in range(1,q):
            if (W*q-1)%d:
                continue
            m=W+d
            r=(W*q-1)//d
            p=r+q
            if r<=W:
                continue
            assert m<p and W*p-m*r==1 and m*q==p*d+1
            assert gcd(m,W)==1 and gcd(m,p)==1
            c["r>W triples"]+=1
            for j,maxe,terms in ((1,0,{0,m}),(p,m,{0}),(q,d,{1})):
                assert (m*j)//p==maxe
                allowed={a for a in range(m*j-p*maxe+1)
                         if (maxe+W*a)%m==0}
                assert allowed==terms
                for a in allowed:
                    H=(maxe+W*a)//m
                    assert p*H-r*a<=j
                    assert m*(p*H-r*a)==p*maxe+a
                c["top coefficients"]+=1
            for e in range(m+W):
                k=ceil(p*e,m)
                a=m*k-p*e
                H=W*k-r*e
                assert k<=p+r
                assert 0<=a<m and m*H-W*a==e and p*H-r*a==k
                assert (m*k)//p==e
                assert (p*e+(m-1))//m==k
                assert e-W<m
                assert p*(e-W)<p*e-1
                assert (a==0)==(e%m==0)
                c["saturation degrees"]+=1
                if m<=42:
                    for i in range(1,e):
                        j=e-i
                        ki,kj=ceil(p*i,m),ceil(p*j,m)
                        delta=ki+kj-k
                        assert delta in (0,1)
                        assert m*ki-p*i+m*kj-p*j==a+m*delta
                        c["carry "+str(delta)]+=1
            for t in (1,2,3,9,40):
                assert (m-1)-(3*m-W)==-(m+d+1)
                # The expressions for twice genus minus two are affine in R.
                for R in (0,1):
                    g=R-(m+d+1)*t
                    assert p*g+(p-1)*(m+1)*t==p*R-t*q*m-m*t
                    assert q*g+(q-1)*(d+1)*t==q*R-t*q*m-(d+1)*t
                    c["genus comparisons"]+=1
for h in range(2,101):
    p=5*h-3
    r=3*h-2
    assert ceil(2*p-1,r)==4
    for n in range(1,31):
        for k in range(31):
            t=n+3*k
            b=(5*t+n)//3
            assert b==2*t-k
            assert (4*t<=2*b)==(k==0)
            c["single prefix rows"]+=1
for label in sorted(c):
    print(label,c[label])
