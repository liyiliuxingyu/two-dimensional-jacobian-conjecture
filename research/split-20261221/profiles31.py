"""Exact local leading-form checks. No search for a Keller counterexample."""
from fractions import Fraction as F
from math import gcd
from sympy import (symbols, diff, binomial, Rational as Q, expand, Poly,
                   degree)

z,x,U,W,rho,a,b,v,j,c,s=symbols("z x U W rho a b v j c s")
total=signed=joint=0
for q in range(3,12):
    for m in range(1,19):
        delta=q*m-1
        for i in range(2,80):
            assert m*i-(1+i*delta)//q >= (i-1+q-1)//q
            if i>2:
                assert m*i-2*((2+i*delta)//(2*q)) >= F(i-2,q)
        for j0 in range(1,25):
            if (j0+m)%2:
                continue
            for i in range(2,60):
                deg=(2*(q*j0+1)+2*i*delta)//(4*q)
                assert j0+m*i-2*deg >= F(i-1,q)
            total+=1
        for r in range(1,6):
            p=r*delta
            if gcd(p,q)>1:
                continue
            B=m*r
            assert q*B==p+r
            for L in range(1,7):
                M=m*L
                R=delta*L
                # At H finite, on the scaled chart and at the corner.
                assert (B+1)*L-M*r==L
                assert -(p+q)*M+R*(B+1)==-L
                assert q*M-R==L
                signed+=1
for q in range(3,8):
    for m,r in ((1,1),(2,1),(1,3),(2,2),(4,2)):
        p=(q*m-1)*r
        if p<=q or gcd(p,q)!=1:
            continue
        for b0 in {m*r, (p-1)//q}:
            if b0!=m*r and q*b0!=p-1:
                continue
            v0=sum(binomial(Q(p,q),k)*z**k for k in range(b0+1))
            jet=Poly(expand(q*(1+z)*diff(v0,z)-p*v0),z)
            assert jet.terms()==[((b0,), (q*b0-p)*binomial(Q(p,q),b0))]
            joint+=1
print("Admissible parity profiles:",total,"signed corner checks:",signed)
print("Truncated binomials with exact derivative multiplicity:",joint)
# G656b and G660b, general symbolic coefficient shifts.
d,e,S,R,nu,A,L=symbols("d e S R nu A L")
assert expand(nu*(d-R-S)+R*(e+nu+rho)-(nu*d+R*e)+(S*nu-R*rho))==0
assert expand((d*L-A*(R+S*L))*nu+R*A*(nu-1) -
              (d*L*nu-A*(R+S*L*nu)))==0
# Distinct extra poles, equal values, and the square-root profile.
for r in range(1,21):
    j1=(W-1)**r-(W-2)**r
    assert Poly(j1**2,W).degree()==2*r-2
    j2=Poly(expand(((z+1)**(2*r)-(z-1)**(2*r))**2),z)
    assert j2.degree()==4*r-2 and all(i[0]%2==0 for i in j2.monoms())
print("40 squared differences: exact top degree for ordinary and double profiles.")
# Use explicit derivatives, including the t-direction, over a polynomial ring.
t,y=symbols("t y")
for g in (y+t, y**2-t, y**3+t*y+1):
    u=c+g*(t*y+y**2+2)
    for k in range(1,9):
        H=1+g**k*(t+y)
        J=diff(u,t)*diff(H,y)-diff(u,y)*diff(H,t)
        assert Poly(J,y,t).rem(Poly(g**k,y,t)).is_zero
print("24 Jacobian minor divisibilities including multiplicities 1 through 8.")
