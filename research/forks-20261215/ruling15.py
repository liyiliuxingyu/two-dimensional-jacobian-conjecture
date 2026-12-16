"""Q204h-i. The two leading terms at the opposite corner, bridge length one."""
from sympy import Rational, symbols, Poly, expand, diff, limit, cancel

s,V,u,z = symbols('s V u z')
a,b,c,d,e,f,g,h,k,l,L,r,t,m,n,j,w = symbols('a b c d e f g h k l L r t m n j w')


def red(x):
    return Poly(expand(x),s).rem(Poly(s**2+Rational(1,8),s)).as_expr().expand()


A = 5*s-Rational(1,2)
B = s-Rational(1,2)
C = 4*s-Rational(1,2)
P = (1+u)*(1-A*u)**2
Q = (1+u)*(1-A*u)
F = ((1-C*u)*V**3+(a*u**2+b*u**3)*V**2
     +(-1+c*u+d*u**2+e*u**3+f*u**4+g*u**5)*V+h*u+k*u**2+l*u**3)
G = (1-B*u)*V**2+L*u**3*V-1+r*u+t*u**2+m*u**3+n*u**4+j*u**5
W = expand(((3*F-u*diff(F,u))*P + u*diff(P,u)*F)*Q*diff(G,V)
           - ((2*G-u*diff(G,u))*Q+u*diff(Q,u)*G)*P*diff(F,V))
W0=W1=0
for v in (4,3,2):
    for j in range(2*v-4):
        assert red(W.coeff(V,v).coeff(u,j))==0
    W0 += red(W.coeff(V,v).coeff(u,2*v-4))*z**(4-v)
    W1 += red(W.coeff(V,v).coeff(u,2*v-3))*z**(4-v)
assert W0==2*z**2-2*a*z-Rational(27,16)
assert W1==(135*s/8-Rational(27,8)+(6*L+20*a*s-6*a-4*b)*z
            +(2*c-3*r-49*s+Rational(19,2))*z**2)
print("corner", W0,W1)
p,D,K,H = symbols("p D K H")
for sign in (-1,1):
    x=sign*p
    # Expansion at the regular (second) center of an arm with a horizontal section
    J=2*w+H+K/(w-x-D)
    J=J.subs({K:2*D**2,H:2*(D-x)})
    assert cancel(J.subs(w,x))==cancel(diff(J,w).subs(w,x))==0
print("horizontal arm residue identity checked")
