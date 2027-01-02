"""G5515--5519. Exact specializations, independent of a Keller realization."""
from math import gcd
from sympy import symbols, cancel, diff, expand, Poly

z,c,a,y,w = symbols("z c a y w")
count=0
for p in range(3,13):
    for q in range(2,p):
        if gcd(p,q)!=1:
            continue
        e=(p-1)*(q-1)
        assert e-2-q*(p-1)==-p-1 and q*(p-1)-p==e-1
        # Check the derivative via the chain rule without expanding high powers.
        h=z*(1-z**e/c**e)
        f=(1-z**e/c**e)**e
        assert cancel(diff(f,z)/h**(e-1)+e**2/c**e)==0
        assert diff(h,z).subs(z,c)==-e
        assert f.subs(z,0)==1 and f.subs(z,c)==0
        count+=1
print("coprime exponent pairs, p=3..12, 2<=q<p:",count)

def F(U,V):
    return V**3-U**2-3*V-2
u0,v0=y**3-3*y,y**2-2
u1,v1=w**3+3*w,w**2+2
assert expand(F(u0,v0))==-4 and expand(F(u1,v1))==0
N0=cancel(-a*3*(v0**2-1)/diff(u0,y))
N1=cancel(-a*3*(v1**2-1)/(-2*diff(u1,w)))
assert expand(N0+a*(y**2-3))==0 and expand(2*N1-a*(w**2+3))==0
for poly,variable in [(N0,y),(N1,w)]:
    P=Poly(poly/a,variable)
    assert P.degree()==2 and P.is_sqf
assert expand((-4*(1+a*z**2/8)**2).diff(z)-(-2*a*z*(1+a*z**2/8)))==0
print("cubic levels:",expand(F(u0,v0)),expand(F(u1,v1)))
print("normal coefficients:", N0, N1)
print("No global polynomial solution was tested.")
