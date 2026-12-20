"""G204g. First row, (4,2), n=2. Computations modulo s^2+1/8."""
from sympy import (symbols, Rational, expand, Poly, groebner, diff,
                   linear_eq_to_matrix)


def red(x):
    return Poly(expand(x),s).rem(Poly(s**2+Rational(1,8),s)).as_expr().expand()


v,u,z,t = symbols("v u z t")
a,b,c,d,e,f,g,h,i,m = symbols('a b c d e f g h i m')
s = symbols('s')
A,B,C,Y = symbols("A B C Y")
P = expand((v-A)*(v-B)**3-v*(v+1)*(v-C)**2)
L = groebner([P.coeff(v,j) for j in (1,2,3)]+
             [Y*P.coeff(v,0)-1],Y,A,C,B,order='lex',domain='QQ')
for w in (A-5*B-2,C-4*B-Rational(3,2),(B+Rational(1,2))**2+Rational(1,8)):
    assert L.reduce(w)[1]==0
print("Belyi data",L)
A = 5*s-Rational(1,2)
B = s-Rational(1,2)
C = 4*s-Rational(1,2)
P0 = red((v+1)**2*(v-A)*(v-C))
T0 = red((v+1)*(v-A)*(v-B))
F = expand(P0/v-3*u**2*v**2+(a*u+b*u**2+c*u**3+2*u**4)*v+
           d*u+e*u**2+(f*u+m*u**2)/v)
G = expand(T0/v+(g*u-2*u**2)*v+h*u+i*u/v)
D = red(((3*F-u*diff(F,u))*diff(G,v)-(2*G-u*diff(G,u))*diff(F,v))*v**3)
assert Poly(D,v).degree()==5
P1 = expand(v*F.coeff(u,1))
T1 = expand(v*G.coeff(u,1))
U = red(P1.subs(v,A)*(A-B)-T1.subs(v,A)*(A+1)*(A-C))
eqs = [c-g,D.coeff(v,5).coeff(u,3),D.coeff(v,5).coeff(u,1),
       D.coeff(v,4).coeff(u,1),P1.subs(v,-1),U]
var = (c,g,a,d,f,h)
M,_ = linear_eq_to_matrix(eqs,var)
det = red(M.det())
print("determinant",det)
assert det!=0
sol = {c:0,g:0,a:(140*s+50)*i/33,d:(152-10*s)*i/33,
       f:(34-50*s)*i/11,h:(280*s+100)*i/99}
assert all(red(x.subs(sol))==0 for x in eqs)
W = red(D.subs(sol).subs(v,1/z)*z**5)
assert W.coeff(z,0)==-2*u**4
assert W.coeff(u,0).coeff(z,2)==Rational(27,16)
R = red(W.subs(z,u**2*t)/u**4)
print("rescaled first two coefficients",R.coeff(u,0),R.coeff(u,1))
assert R.coeff(u,1)==expand((42*s+15)*i*t**2/11)
assert red((42*s+15)*(15-42*s))!=0
for H in (F,G):
    H=H.subs(sol).subs(i,0)
    assert expand(H.subs(u,-u)-H)==0
print("Parity verified")
