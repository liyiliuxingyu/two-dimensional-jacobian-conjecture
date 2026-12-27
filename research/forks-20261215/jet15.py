"""G204e. First row, (1,5), bridge length two, rank three."""
from sympy import (symbols, Rational, expand, factor, diff, rem,
                   Poly, gcd, linear_eq_to_matrix)

# u is xi, v is y, H is the monic polynomial with roots at B,C.
v,u,z,t = symbols("v u z t")
a,b,c,d,e,f,g,h,i = symbols('a b c d e f g h i')
A = v**2+10*v/3+5
B = v+1
H = v**2+11*v/3+Rational(64,9)
K = Rational(64,9)
assert expand(B**3*H-v*A**2-K)==0
F = expand(A*H/v+2*u**2*v**2+(a*u+b*u**2+u**4)*v+c*u+d*u**2+5*K*(e*u+f*u**2)/v)
G = expand(B*H/v+(g*u+u**2)*v+h*u+K*i*u/v)
J = expand((3*F-u*diff(F,u))*diff(G,v)-(2*G-u*diff(G,u))*diff(F,v))
W = expand(z**3*J.subs(v,1/z))
assert W.coeff(z,0) == -u**2
R = expand(W.subs(u,z**2*t))
BC = rem(expand((v*F.coeff(u,1))*B-(v*G.coeff(u,1))*A),H,v)


def system(eqs,unknowns):
    M,C = linear_eq_to_matrix(eqs,unknowns)
    assert M.det().is_Rational and M.det()!=0
    print("unknowns, determinant", unknowns, M.det())
    return dict(zip(unknowns,(M.inv()*C).applyfunc(expand)))


eq = system([BC.coeff(v),BC.coeff(v,0),R.coeff(z,3).coeff(t,1)],(a,c,e))
R = expand(R.subs(eq))
assert all(R.coeff(z,k)==0 for k in range(4))
L = R.coeff(z,4).coeff(t,1)
assert expand(R.coeff(z,4)+t**2-L*t+320*Rational(1,9))==0
L0,r,w = symbols("L0 r w")
rr = R.coeff(z,5)
assert expand(rr-rr.coeff(t,1)*t+7*t**2+3520*Rational(1,27))==0
eq2 = system([L-2*L0,rr.coeff(t,1)-32*L0/3],(g,h))
R = expand(R/z**4)
R = expand(R.subs(f,i*(e-i)).subs(eq).subs(eq2).subs({i:L0*r,t:L0*w}))
assert all(k%2==0 for (k,),coef in Poly(R,L0).terms())
R = expand(R.subs(L0**2,Rational(320,9)))
print(eq,eq2)
assert expand(R.coeff(z,0)+Rational(320,9)*(w-1)**2)==0

W = 1
for k in range(1,3):
    D0 = sum(diff(R.coeff(z,j),w).subs(w,W)*z**j for j in range(k+1))
    W += expand(D0).coeff(z,k)*9/640*z**k
assert expand(W).coeff(z,1)==-Rational(5,3)
V = expand(sum(R.coeff(z,j).subs(w,W)*z**j for j in range(6)))
assert V.coeff(z,0)==V.coeff(z,1)==0
eq3 = system([V.coeff(z,k) for k in (2,3)],(b,d))
print(eq3)
a0,b0 = [factor(V.coeff(z,k).subs(eq3)) for k in (4,5)]
print("critical value coefficients",a0,b0)
assert gcd(a0,b0)==1
print("coprime over QQ")
