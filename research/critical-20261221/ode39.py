"""G1200--1204. Exact calculations for the normalized differential identities."""
import sympy as s

x, a, b, c, p, q, X, l, rho, beta = s.symbols("x a b c p q X l rho beta")


def check(v):
    assert s.cancel(v) == 0


# Inversion of the original coordinate t=1/X. Test on indeterminates.
t = s.Symbol("t")
D, E, F = [sum(m*t**i for i, m in enumerate(s.symbols(letter+"0:"+str(n+1))))
           for n, letter in [(4, "D"), (2, "E"), (6, "F")]]
L = l*t
D0 = s.expand(X**4*D.subs(t, 1/X))
F0 = s.expand(X**6*F.subs(t, 1/X))
E0 = s.expand(X**2*E.subs(t, 1/X))+6*l**3
beta0 = beta*l**2+(4*a-6)*l**3
check(X**8*(D**2-E*F-L**3*F.diff(t)).subs(t, 1/X)
      - (D0**2-E0*F0+l**3*X*F0.diff(X)))
check(X**6*(rho*F-(E+beta*L**2)*D-a*L**3*D.diff(t)).subs(t, 1/X)
      - (rho*F0-(E0+beta0)*D0+a*l**3*X*D0.diff(X)))
print("both inversion formulas pass")

az = s.symbols("d0:4")
e = x**2+c


def T(f):
    return (p*x+q)*s.diff(f, x)


d = x**4+sum(v*x**i for i, v in enumerate(az))
f = s.expand((e+b)*d+a*T(d))
poly = s.Poly(d*d-e*f-T(f), x)
sol = {}
for j in range(3, -1, -1):
    row = poly.nth(j+4).subs(sol)
    assert row.diff(az[j]) == 1
    sol[az[j]] = -s.expand(row.subs(az[j], 0))
d = s.expand(d.subs(sol))
check(d-(x**4+(4*a*p+b+2*c+6*p)*x**2+(4*a+6)*q*x
         +c**2+b*c+(2-2*a)*b*p-(8*a*a+4*a+12)*p*p))
f = s.expand(f.subs(sol))
G = s.Poly(d*d-e*f-T(f), x)
assert G.degree() == 3
check(G.nth(2).subs({p:0, q:1})-6*(2*a*a+3*a+3))
print("monic elimination and constant derivative case pass")

w = [s.factor(G.nth(j).subs(p, 1)) for j in range(4)]
b1 = -(10*a**2+11*a+15)/(a-1)
check(w[3]-2*q*(a-1)*(b-b1))
c1 = 3*(4*a**3-7*a**2-6*a-15)/(4*(a-1)**2)
check(w[1].subs(b, b1)+16*q*(2*a**2+4*a+3)*(c-c1))
q2 = (a+3)*(2*a+1)*(12*a**3+37*a**2+46*a+25)/(4*(a-1)**2*(2*a**2+3*a+3))
check(w[2].subs({b:b1, c:c1})-6*(2*a**2+3*a+3)*(q**2-q2))
rem = -48*(a+1)*(a+2)*(2*a**2+4*a+3)*(a**3-2*a**2-5*a-6)*(
    3*a**3+4*a**2+3*a-1)/((a-1)**4*(2*a**2+3*a+3))
check(w[0].subs({b:b1, c:c1}).subs(q**2, q2)-rem)
for i in [-1, 1, -s.Rational(1, 3), s.Rational(1, 3)]:
    assert 3*i**3+4*i**2+3*i-1 != 0
print("nonzero offset case: last expression", rem)

dd, ff = [v.subs({p:1, q:0}) for v in (d, f)]
b0 = -2*(2*a**2+a+3)/(a-1)
h = (a-1)**2*(2*a**2+4*a+3)
c0 = -6*(a**2+2*a+3)/h
check(w[0].subs(q, 0)+2*(a-1)*(b-b0)*dd.subs(x, 0))
check(w[2].subs({q:0, b:b0})+8*h*(c-c0)/(a-1)**2)
for v in w:
    check(v.subs({q:0, b:b0, c:c0}))
m = 6*a*(a+2)**2
n = 6*a*(a+2)*(2*a+1)**2*(a*a+2*a+3)
z = 12*a*(2*a+1)**2*(a*a+a+1)**2*(a*a+2*a+3)
g = X**3-m*X**2+n*X-z
check(ff.subs({b:b0, c:c0})-(2*a/h)**3*g.subs(X, h*x*x/(2*a)))
print("zero offset case: normalized cubic verified")
print("All polynomial checks passed.")
