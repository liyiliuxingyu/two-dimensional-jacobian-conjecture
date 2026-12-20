"""G157e, j, k. Formal coefficient checks only, no numerical samples."""
from math import comb
import sympy as S

# The r=3 branch uses the Laurent expansion at u=infinity.
s, a, b, c = S.symbols("s a b c")
g = a*s**2 + b*s**3 + c*s**4
h = sum(S.binomial(S.Rational(3, 2), i)*g**i for i in range(5)).expand()
assert S.expand(h.coeff(s, 7)+3*b*(a*a-4*c)/16) == 0
assert S.expand(h.coeff(s, 9).subs(c, a*a/4)+b**3/16) == 0
print("G157e Laurent coefficients", S.factor(h.coeff(s, 7)), S.factor(h.coeff(s, 9).subs(c, a*a/4)))

# Compute the full 3x3 determinant, eliminating z^2 before homogenization.
x,y,z,a,b,c,d,e,f,g,l,m,v = S.symbols("x y z a b c d e f g l m v")
V = x*y*y-x**3+a*x*x+c*y*y+d*x+e*y+f
X = x**3+3*x*z+S.Rational(3,2)*(b*x*y+y*y-x*x)+g*z+l*x+m*y
Y = x*x+2*z+b*y
r = S.det(S.Matrix([[q.diff(i) for i in (x,y,z)] for q in (X,Y,z*z-V)]))
D = S.rem(S.expand(r), z*z-V, z).subs(y,x*v).as_poly(x,z)
expected = {
    (3,0): 12*b*v**2-6*b-4*g*v-6*v**3+6*v,
    (2,0): 6*a*b-12*a*v+12*b*c*v**2+b*g*v**2-3*b*g-4*c*g*v-12*c*v+4*l*v-2*m*v**2+6*m,
    (1,1): 3*b**2*v-6*b+12*c*v-4*m,
    (1,0): 2*a*b*g-4*a*m+6*b*d+9*b*e*v+4*c*l*v-6*d*v-2*e*g-6*e,
    (0,1): 2*b*l+6*e,
    (0,0): b*d*g+6*b*f-2*d*m+2*e*l,
}
assert D.as_dict() == expected
print("G157j Jacobian determinant coefficients", sorted(expected))

# G157k. Use a general polynomial of degree at most two in x and y.
T,R,w,A,B,C,F,L,mu,nu,xi,lam = S.symbols("T R w A B C F L mu nu xi lam")
x = T**2+R
y = w*x+A*T+B
f3 = (x*(y*y-x*x)+a*x*x+b*x*y+c*y*y+d*x+e*y+f).expand()
for i in range(4):
    qi = f3.coeff(R, i)
    assert S.degree(qi,T) == 6-2*i
    assert S.expand(qi.coeff(T,6-2*i) - comb(3,i)*(w*w-1)) == 0
al = S.Symbol("alpha")
Z = al*T**3 + C*T**2+F*T+L+(3*al*T/2+g)*R
p = S.expand(Z**2 - f3).subs(w**2, al**2+1).expand()
assert p.coeff(R,3) == -al**2
for q in [p, S.rem(p,R**3-mu*T-nu*R**2-xi*R-lam,R).expand()]:
    assert q.coeff(T,2).coeff(R,2) == -3*al**2/4
print("G157k coefficient of T^2 R^2 before and after reduction", -3*al**2/4)
