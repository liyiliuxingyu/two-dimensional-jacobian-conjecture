"""Exact algebra checks of the charts, moments and affine operator."""
from fractions import Fraction as Q
import sympy as s
from math import comb

t,X,w,T,f,b,x,y=s.symbols("t X w T f b x y")
def jac(U,V,a,c):
    return s.cancel(s.diff(U,a)*s.diff(V,c)-s.diff(U,c)*s.diff(V,a))

for k in range(3,18):
    g=X**(k+1)+b*X**k+2*X
    assert jac(X**k*w+g,1/X,X,w)==X**(k-2)
    assert jac(1/x+b+x**k*y,1/x,x,y)==x**(k-2)
    A=(k+1)//3
    C=k-1-A
    assert s.expand(jac(T**A*f**(k*A-1),T**C*f**(k*C),T,f)-
                    C*(T*f**(k+1))**(k-2))==0
for u in range(2,9):
    assert jac(X**u/t,1/X,t,X)==X**(u-2)/t**2
print("G866-868 and G897, 15 chart and 7 opposite-weight checks")

def binom(a,n):
    z=Q(1)
    for j in range(n):
        z=z*(a-j)/(j+1)
    return z

count=0
for c in range(3,9):
    for u in range(2,7):
        B=c*u
        k=B-1
        for j in range(2,2*u+3):
            e=Q(j-1,B)
            # coefficient of z^(-1) before and after z -> z+b
            v=sum(binom(e,i)*k**i*binom(k*e,j-i)*(-1)**(j-i)
                  for i in range(j+1))
            assert v==binom(e,j)*B**j
            if j==2:
                assert v==-Q(k,2)
            if j==u or j==u+1:
                assert v
            count+=1
        for a in range(1,4):
            e=Q(a,c)
            j=u*a+1
            assert sum(binom(e,i)*binom(e*k,j-i) for i in range(j+1))==0
            assert (binom(e,j)!=0)==(a%c!=0)
print("G900 and G909, translated moments",count)

z=s.Symbol("z")
for c,u in [(3,2),(3,3),(4,2),(4,3),(5,3)]:
    B=c*u
    k=B-1
    ell=(c-1)*u
    eta=s.Rational(c-1,c)
    # Solve (906) with RHS=1 at beta=1. Clear the two linear denominators.
    a=s.symbols("a:"+str(ell+1))
    L=sum(x*z**i for i,x in enumerate(a))
    P=s.expand((z+k)*(z-1)*(s.diff(L,z)-1)-eta*((z-1)+k*(z+k))*L)
    sol,=s.linsolve(s.Poly(P,z).all_coeffs(),a)
    assert sol[-1] and all(x.is_Rational for x in sol)
    F=s.expand(b*L.subs(dict(zip(a,sol))).subs(z,z/b))
    assert s.expand((z+k*b)*(z-b)*(s.diff(F,z)-1)-eta*((z-b)+k*(z+k*b))*F)==0
    assert F.coeff(z,ell)==sol[-1]*b**(1-ell)
    print("G906 c u leading",c,u,sol[-1])

M,v=s.symbols("M v")
F=s.Function("F")(t)
K=s.Function("K")(t)
def op(Y,a):
    return F*s.diff(Y,t)-a*s.diff(F,t)*Y
assert s.expand(op(F*K,v+1)-F*op(K,v))==0
print("G912 shift verified")
