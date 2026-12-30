"""Exact comparisons on normalized projection fiber products."""
from math import gcd
import sympy as sp
from fractions import Fraction as F
z=sp.Symbol("z")

def order(H):
    return min(v[0] for v in H.monoms())
def both(a,g,b,h,self_pair=False):
    # f_i=u^a and f_j=v^b, with g,h given in their own parameter.
    d=gcd(a,b)
    m=min(a,order(sp.Poly(g-g.subs(z,0),z)))
    r=min(b,order(sp.Poly(h-h.subs(z,0),z)))
    assert gcd(a,*[i for (i,) in sp.Poly(g,z).monoms()])==1
    assert gcd(b,*[i for (i,) in sp.Poly(h,z).monoms()])==1
    assert d in (1,2,3,4,6)
    xi={1:1,2:-1,3:(-1+sp.sqrt(-3))/2,4:sp.I,6:(1+sp.sqrt(-3))/2}[d]
    # representatives of (mu_a x mu_b)/mu_lcm
    L=a*b//d
    roots=other=0
    same=int(g.subs(z,0)==h.subs(z,0))
    for i in range(int(self_pair),d):
        # For the cases below, b/d is coprime to d.
        assert gcd(b//d,d)==1
        y=sp.expand(g.subs(z,z**(b//d))-h.subs(z,xi**i*z**(a//d)))
        Q=sp.Poly(y,z,extension=True)
        assert Q.degree()>0
        zero=order(Q)
        q=order(sp.Poly(y-y.subs(z,0),z,domain=Q.domain))
        # Nonzero roots counted without multiplicity.
        B=Q.sqf_part().degree()-same
        # Divisor of H' away from zero and the zero set of H.
        D=Q.diff()
        D=D.exquo(sp.Poly(z**order(D),z,domain=Q.domain))
        while (F0:=sp.gcd(Q,D)).degree()>0:
            D=D.exquo(F0)
        E=D.degree()
        assert Q.degree()-zero>=B and E>=0
        W=F(m*r,d)
        V=F((a-m)*(b-r),d)
        err=E+(1-same)*(q-W)
        assert B+same*W==L-(b//d)*(a-m)-(a//d)*(b-r)+V+err
        assert err>=0
        roots+=B
        other+=err
    if self_pair:
        left=m*(m-1)+roots
        right=(a-1)*(2*m-a)+(a-m)*(a-m-1)+other
        assert roots%2==0 and other%2==0
    else:
        left=m*r*same+roots
        right=a*b-b*(a-m)-a*(b-r)+(a-m)*(b-r)+other
    assert left==right
    return (int(left),int(other))

self_cases=cross_cases=positive=0
for a in (2,3,4,6):
    for m in range(1,a+2):
        g=z**m+z**(a+1)+2*z**(2*a-1)+z**(3*a+1)
        left,error=both(a,g,a,g,True)
        positive+=error>0
        self_cases+=1
for a,b in ((2,3),(3,4),(4,5),(5,6),(2,2),(2,6),(4,4)):
    for m in range(1,4):
        for r in range(1,4):
            for shift in (0,1):
                g=z**m+z**(2*a+1)
                h=shift+3*z**r+2*z**(b+1)
                left,error=both(a,g,b,h)
                positive+=error>0
                cross_cases+=1
print("monomial projection tests",self_cases,cross_cases,"with extra contact",positive)

# Nonzero constant at infinity on t^2=u^2+1 with heights t and u+1.
t=(z+1/z)/2
u=(1/z-z)/2
assert sp.cancel(t*t-u*u)==1
H=t-u-1
L=sp.factor(H.diff(z)/H/(t*t).diff(z))
def val(R):
    p,q=sp.fraction(sp.cancel(R))
    return order(sp.Poly(p,z))-order(sp.Poly(q,z))
assert val(L)==3 and val(L.subs(z,1/z))==2
assert val(H)==0 and val(H+1)==1
assert sp.cancel((H-(z-1)))==0
print("nonzero limit term",1,"log derivative",L)

# Local test with two simultaneously ramified projections.
U,V=sp.symbols("U V")
a,b=4,6
x,y=U**a,V**b
for m,r in [(1,1),(3,5),(5,5),(5,7),(7,11)]:
    g,h=U**m,V**r
    P=x.diff(U)/U**(min(a,m)-1)
    Q=y.diff(V)/V**(min(b,r)-1)
    T=sp.cancel(g.diff(U)/U**(min(a,m)-1)*Q-h.diff(V)/V**(min(b,r)-1)*P)
    B=sp.resultant(x-y,T,V)
    I=order(sp.Poly(sp.resultant(x-y,g-h,V),U))
    M,R=min(a,m),min(b,r)
    assert order(sp.Poly(B,U))==I-M*R+(a-M)*(b-R)
print("two ramified charts",5)
