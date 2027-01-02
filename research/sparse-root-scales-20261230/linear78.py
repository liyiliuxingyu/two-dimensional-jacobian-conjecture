"""Linear base: distinct evaluation values at the four roots."""
from math import factorial
import sympy as s
u,d,t,x=s.symbols("u d t x")
def F(n,v):
    return sum((-1)**j*factorial(n)//factorial(n-j)*v**(n-j) for j in range(n+1))
R=F(4,4*u)/8
v=(4-d)*u
G=s.resultant(R,F(4,v)+t*F(3,v),u)
disc=s.Poly(s.discriminant(G,t),d)
fac,factors=disc.factor_list()
print("quartic discriminant",fac,[(t.degree(),m) for t,m in factors])
assert s.expand(F(4,v)-v**4+4*F(3,v))==0
assert fac==8226356490141696
Q=next(f.as_expr() for f,n in factors if f.degree()==12)
assert s.expand(disc.as_expr()-fac*d**12*(d-4)**48*Q**2)==0
W=s.Poly(s.cancel(Q.subs(d,1/(1+x))*(1+x)**12),x)
assert W.degree()==12 and all(c>0 for c in W.all_coeffs())
print("shifted descending",*W.all_coeffs())
A=s.rem(F(3,v)*s.invert(u**4,R,u),R,u)
assert s.rem(A*u**4-F(3,v),R,u)==0
A=s.Poly(A,u)
assert s.expand(A.nth(3)-32*d**3/3)==0
assert s.expand(A.nth(2)+A.nth(3)*(1-t)-32*d**2*(3-d*t)/3)==0
print("leading coefficients",A.nth(3),A.nth(2))
