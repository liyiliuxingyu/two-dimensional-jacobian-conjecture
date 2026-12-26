"""G157h-j. Local Jacobian coefficients on a cubic surface, over characteristic zero."""
import sympy as s

x, y, z, a, c, d, e, f, b, g, l, m, v, t, u = s.symbols(
    'x y z a c d e f b g l m v t u')
H = x*(y*y-x*x)+a*x*x+c*y*y+d*x+e*y+f
Y = x*x+2*z+b*y
X = x**3+3*x*z+3*b*x*y/2+3*(y*y-x*x)/2+g*z+l*x+m*y


def det(p, q):
    return X.diff(p)*Y.diff(q)-X.diff(q)*Y.diff(p)


J = s.expand(2*z*det(x,y)+H.diff(y)*det(x,z)-H.diff(x)*det(y,z))
J = s.rem(J, z**2-H, z).expand()
F = s.expand(t**6*J.subs({x:1/t**2, y:v/t**2, z:u/t**3}))
assert not (F.coeff(t,0)+6*v**3-12*b*v**2-(6-4*g)*v+6*b).expand()
assert not (F.coeff(t,1)-u*((3*b*b+12*c)*v-6*b-4*m)).expand()
assert not (F.coeff(t,3)-u*(2*b*l+6*e)).expand()
assert F.coeff(t,5) == 0 and s.degree(F,t) == 6

for h in (s.Integer(0), s.sqrt(s.Rational(-3,2)), -s.sqrt(s.Rational(-3,2))):
    sub = {b:3*h/2, g:(6+18*h**2)/4, c:-9*h**2/16, m:-9*h/4}
    P = F.subs(sub).expand()
    assert (P.coeff(t,0)+6*(v-h)**3).expand() == 0
    assert P.coeff(t,1) == 0
    rows = [p.subs(v,h).expand() for p in (
        P.coeff(t,2), P.coeff(t,2).diff(v),
        P.coeff(t,3).coeff(u), P.coeff(t,4))]
    sol = s.solve(rows, [a,l,e,d], dict=True)
    expected = ({a:l/3,e:0} if h == 0 else
                {a:-s.Rational(99,32),l:-s.Rational(297,128),
                 d:s.Rational(891,512), e:297*h/256})
    assert sol == [expected], sol
    K = s.Symbol('K')
    final = J.subs(sub).subs(expected).subs(y,K+h*x).expand()
    assert not (final.free_symbols & {x,y,z})
    assert s.degree(final,K) == 3
    assert (H.subs(sub).subs(expected).subs(y,K+h*x).expand().coeff(x,3)
            == h**2-1 != 0)
    print("direction",h,"constraints",rows)
    print("solution",expected,"Jacobian",final)
