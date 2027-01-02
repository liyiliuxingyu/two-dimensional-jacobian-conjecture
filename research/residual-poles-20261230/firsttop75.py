"""Exact first-family tests on original polynomials and smaller residue rings."""
from fractions import Fraction as Q
from pathlib import Path
from math import factorial as fac,comb
import sys
from sympy import primerange
from flint import nmod_poly as NP
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path("research") if __file__=="<stdin>" else Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"punctured-graphs-20261230"))
from logdepth74 import low,residue,polynomial,theta,z,data


def reduced(f,p,s):
    a,c=low(f,p,s)
    g=residue(c,p,s.denominator,min(c))
    return a,g*pow(int(g[g.degree()]),-1,p)


def check_full(p,n,u,t):
    # All these tests have i=1. Keep actual leading constants for addition.
    s=Q(1,p)
    N=2*n+1
    m=n//2
    f,g=[polynomial(n,h,t) for h in (u,-u)]
    w=2*(1+t*z)*(theta(f)*g-f*theta(g))+2*u*z*f*g
    _,S,gamma,a=data(n,p,u,s)
    vf,F=reduced(f,p,s)
    vg,G=reduced(g,p,s)
    b=F.gcd(G)
    assert b.degree()==2 and vf==vg
    # The terms of degree < p-S in the logarithmic derivative.
    c,d=divmod(p//2,2)
    h=[fac(c)//fac(c-j)*(4*u)**j*pow(fac(2*j+d),-1,p)%p
       for j in range(c+1)]+[0]*p
    L=[0]
    for j in range(1,p-S):
        L.append((j*h[j]-sum(L[k]*h[j-k] for k in range(1,j)))%p)
    L[0]=(m-c)%p
    if p==11:
        assert L==[0,5,10,0,1]
        L[2]=-1
    r=theta(f)-sum((x*z**i for i,x in enumerate(L)),0)*f
    K=2*u*z*(N+2*m*t*z)
    v4=K*f**2*g-6*(1+t*z)*w*r
    vw,W=reduced(w,p,s)
    vr,R=reduced(r,p,s)
    ve,V=reduced(v4,p,s)
    assert Q(vw-vf-vg,p)==Q(vr-vf,p)==a and R.gcd(b).degree()==0
    assert W.gcd(b**4)==b**3 and V.gcd(b**4)==b**3
    assert Q(ve-2*vf-vg,p)==2*a
    if p==11:
        assert R==NP([10,0,3,1],p) and b==NP([3,0,1],p)
        assert W==b**3
    if p%4==1:
        assert (-gamma**2*comb(p//2,p//4)**2)%p==1
    print("p",p,"n",n,"weight",2*a,"reduced gcd",b,"order in fourth test",3)


def residue_case(p,J):
    # Coefficients in increasing powers. Compute both signs separately.
    c,d=divmod(J,2)
    y=NP([0,1],p)
    def make(U):
        return NP([fac(J)//fac(J-2*k)//fac(k)*pow(4*U,-k,p)%p
                   for k in reversed(range(c+1))],p)
    F,G=make(1),make(-1)
    W=2*y*(F.derivative()*G-F*G.derivative()+F*G)
    assert 2*y*W.derivative()+(2*d-1)*W==2*(2*J+1)*y*F*G
    b=F.gcd(G)
    if J==p//2:
        assert b.degree()==0 and W==2*y**(2*c+1)
    if not b.degree():
        return 0
    assert J!=p//2 and W.gcd(b**4)==b**3
    # W=2FGD and D'= (2J+1)/6 at a common root.
    assert (3*W.derivative().derivative().derivative()-
            6*(2*J+1)*F.derivative()*G.derivative())%b==0
    return 1


def parity(p):
    c=p//4
    C=comb(2*c,c)
    squares={i*i%p for i in range(1,p)}
    L=sum((0 if r==0 else (1 if r in squares else -1))
          for r in ((x**3-x)%p for x in range(p)))
    assert abs(L)<=p-3 and L%2==0 and (L+(-1)**c*C)%p==0
    assert (C*C-1)%p and (-fac(c)**4*C*C)%p==1


def main():
    for p,J in [(11,6),(29,13),(37,25),(41,21)]:
        check_full(p,p*J+p//2,1,p)
    total=shared=0
    for p in primerange(5,108):
        for J in range(2,p):
            total+=1
            shared+=residue_case(p,J)
    print("Residual equations",total,"with common factor",shared)
    ps=[p for p in primerange(5,2000) if p%4==1]
    for p in ps:
        parity(p)
    print("Integer sums and factorials",len(ps))


if __name__=="__main__":
    main()
