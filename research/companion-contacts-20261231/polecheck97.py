"""Exact identities in G6431--6445, without assuming the existence of a Keller map."""
from sympy import (Matrix, Poly, cancel, diff, expand, fraction, gcd, symbols,
                   oo, limit)
u,t,A,B,C,D,a,b,x,y,N,q,r = symbols("u t A B C D a b x y N q r")

def tangent(L, h, mu):
    slope = cancel(diff(L,u))
    J, g = fraction(slope)
    assert max(Poly(j,u).degree() for j in (J,g)) == mu
    intercept = cancel(L-u*slope)
    assert cancel(diff(intercept,u)+u*diff(slope,u)) == 0
    S = cancel(g*intercept)
    assert gcd(Poly(J,u),Poly(g,u)).degree() == 0
    assert max(Poly(j,u).degree() for j in (J,g,S)) == h
    print("degrees",h,mu,"slope",slope,"intercept",intercept)
    return slope,intercept

m,c = tangent(A*u**2+B*u+C+D/u,4,3)
assert cancel(diff(m,u)-2*A-2*D/u**3)==0
m,c = tangent(A*u+B+C/u+D/(u-1),4,4)
assert cancel(diff(m,u)-2*(C*(u-1)**3+D*u**3)/(u**3*(u-1)**3))==0
for d,k in ((D,2),(-C,3)):
    assert limit((m-A).subs(D,d)*u**k,u,oo) != 0
    assert limit((c-B).subs(D,d)*u**(k-1),u,oo) != 0
for pole in (0,1):
    assert limit(diff(c/m,u),u,pole)==-2
m,c = tangent(A*u+B+C/u+D/u**2,3,3)
assert 2*limit(diff(c/m,u),u,0)==-3
assert cancel(diff(m,u).subs(u,-3*D/C))==0
assert cancel(diff(m,u,2).subs(u,-3*D/C))!=0
m,c = tangent(u**3,3,2)
assert (m,c)==(3*u**2,-2*u**3)

v,z = b**2-2*t,b**3-3*t*b
assert Matrix([v,z]).jacobian([t,b]).det()==6*t
assert expand(z**2-v**3+3*t**2*v-2*t**3)==0
for k in range(1,17):
    beta = B*x**(-k)+x+x**(2*k-1)
    spec = {t:C*x**(-k),b:D*x**(2*k+1)*y+beta}
    assert cancel(Matrix([v.subs(spec),z.subs(spec)]).jacobian([x,y]).det()
                  +6*k*C**2*D)==0
for k in range(2,257):
    f,h = q/r**2,q**2/r**3
    lhs = h*f**((k-3)//2) if k%2 else f**(k//2)
    assert cancel(lhs*r**k-q**((k+1)//2))==0
count = 0
for k in range(1,257):
    for j in range(1,257):
        small,large = (2*j,3*j) if 2*j>k else (k,k+j)
        if 2*j!=k:
            assert large%small
            count+=1
print("symbolic determinants 16; parity checks 255; strict nondivisibility",count)
print("No conclusion about all algebraic surfaces or all Keller maps.")
