"""Check affine graphs for the two fixed monic cubics over QQ."""
import sympy as s
x,a,b,c,h,g,r=s.symbols('x a b c h g r')
def pq(a,x,d,L,H):
    u=x-d
    return ((a*L**2+u*L*H+a**2*H**2).expand(),(u*L**3+6*a**2*L**2*H+3*a*u*L*H**2+(u**2-2*a**3)*H**3).expand())
P,Q=pq(a,x,3*b,x+b,1-a)
ep=P-x**2-s.Rational(3,64)
eq=Q-x**4-9*x**2/8

assert ep.coeff(x,1)==(2*b*(2*a-1)).expand()
assert s.factor(ep.coeff(x,0).subs(a,s.Rational(1,2))-s.Rational(1,64)+b*b)==0
assert s.factor(eq.coeff(x,2).subs(a,s.Rational(1,2))-s.Rational(1,8)+6*b*b)==0
assert eq.coeff(x,1).subs(b,0)==0
print("F6: b=0 gives zero slope; a=1/2 demands both 1/64 and 1/48")
# Keep the prescribed mixed term, allowing any nonzero slope in Q.
b=5
r=-450
D=(3*a*b+b**3+3*g)/2
c=r-a**2-a*b**2+b*(3*a*b+b**3+g)/2
P,Q=pq(a,x,D,b*x+c,x+g)
P0=5*x**3-450*x**2+12825*x-111375
Q0=x**5-12150*x**3+850500*x**2-22416750*x+s.Rational(422364375,2)
eqs=[(P-P0).coeff(x,i) for i in (1,0)]+[(Q-Q0).coeff(x,i) for i in (3,2)]
assert (P-P0).coeff(x,3)==0 and (P-P0).coeff(x,2)==0
assert (Q-Q0).coeff(x,5)==0 and (Q-Q0).coeff(x,4)==0
E=[s.expand(4*u) for u in eqs]
R=[s.Poly(s.resultant(E[0],E[i],g),a,domain=s.QQ) for i in (1,2)]
r=a*a-5*a-5
assert s.gcd(*R).monic().as_expr()==r
z=E[0].coeff(g,2)*E[2]-E[2].coeff(g,2)*E[0]
assert s.expand(s.rem(z,r,a)+150*(3*a*g+30*a-20*g-255))==0
assert s.rem((3*a-20)*(g+3*a+15)-(3*a*g+30*a-20*g-255),r,a)==0
assert s.gcd(3*a-20,r)==1
slope=(Q-Q0).coeff(x,1)
assert s.rem(slope.subs(g,-3*a-15),r,a)==0
print("F8: resultant degrees", [v.degree() for v in R], "monic gcd",r)
print("F8: g=-3a-15, slope reduces to zero")
B=s.groebner(eqs,g,a,domain=s.QQ)
assert B.reduce(slope)[1]==0
print("F8: independent Groebner basis", [k.as_expr() for k in B.polys])
# Scaled parametrization of the critical conic of F6.
Z=s.symbols('Z')
X2=(Z-4)**2-3
assert s.expand(X2**2+72*X2+16*(Z-4)**3-(Z**4-30*Z**2-16*Z+81))==0
print("F6: W=Z^4-30Z^2-16Z=-4096*tau-81")
