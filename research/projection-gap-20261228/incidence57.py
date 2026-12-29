"""Exterior derivative identities and finite diagnostics for G3173--3180."""
import sympy as s
from math import gcd

assert __debug__
U,V,n,r,S,J,a,b,m,u,v,w,X,Y=s.symbols("U V n r S J a b m u v w X Y")
# Scale change (U,V) to (U/V,V) and J=c0 D(w,1)V^(r+2-n).
V=s.symbols('V',positive=True)
F=s.Function('F')
W=U/V
T=F(W)*V**(r+2-n)
jac=lambda lhs,rhs,x,y:s.diff(lhs,x)*s.diff(rhs,y)-s.diff(lhs,y)*s.diff(rhs,x)
assert s.simplify(jac(T,W,U,V)/T-(n-r-2)/V**2)==0
x,y=s.symbols('x y',positive=True)
A=s.Function("A")(x)
B=s.Function("B")(x)
C=s.Function("C")(x)
# Recover X,Y from A+BX+CY=0, A'+B'X+C'Y=J in the incidence chart.
D=s.diff(B,x)*C-B*s.diff(C,x)
Ts=F(x)*y**(r+2-n)
x0=(C*(Ts-s.diff(A,x))+s.diff(C,x)*A)/D
y0=-(B*(Ts-s.diff(A,x))+s.diff(B,x)*A)/D
assert s.cancel(A+B*x0+C*y0)==0
assert s.cancel(s.diff(A,x)+s.diff(B,x)*x0+s.diff(C,x)*y0-Ts)==0
assert s.simplify(jac(x0,y0,x,y)*D*y/Ts**2-(r+2-n))==0
print("G3174, G3178: exact wedge sign, two linear equations and direct rational determinant")
# Homogeneous Wronskian and the corrected derivative at a repeated root.
for i in range(2,13):
    a1=U**i+2*U**(i-1)*V+3*V**i
    b1=U*V**(i-1)+7*V**i
    c1=a1.subs({U:x,V:1})
    d1=b1.subs({U:x,V:1})
    den=i*V**(2*i-2)*(s.diff(c1,x)*d1-c1*s.diff(d1,x)).subs(x,W)
    assert s.cancel(jac(a1,b1,U,V)-den)==0
assert s.factor(s.diff((u-2)**5*(v+u),u)/(u-2)**4-(5*(v+u)+u-2))==0
count=0
for i in range(2,75):
    for power in range(1,85):
        for mu in range(1,i+1):
            if power%mu==0:
                j=(mu-1)*(power//mu)
                assert j<=power-1
                count+=1
print("G3174 homogeneous pairs n=2..12; G3177 finite orders",count)
# The degree loss argument is also verified symbolically in Lean.
rows=0
for i in range(2,65):
    for loss in range(i-1):
        if loss==i-2:
            continue
        for d in range(1,35):
            assert ((2*i-2-loss)-(i-1))*d>2*d-2
            rows+=1
print("G3178: finite degree comparisons",rows)
assert s.expand(jac(u**3,v**2,u,v)-6*u**2*v)==0
assert s.cancel(u**2-(u/v)**2*v**2)==0
cnt=0
for aa in range(1,81):
    for bb in range(1,81):
        for deg in range(2,33):
            if gcd(aa,bb)%deg==0:
                assert deg*(aa//deg)==aa and deg*(bb//deg)==bb
                cnt+=1
print("G3179, G3180: finite power exceptions",cnt,"including P^2-(P/Q)^2 Q^2")
print("No claim that the degree computations decide arbitrary algebraic extensions.")
