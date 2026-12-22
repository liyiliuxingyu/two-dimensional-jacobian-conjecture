"""G1180--1183. Symbolic checks of the top two coefficients over QQ."""
from sympy import Poly, QQ, cancel, diff, factor, symbols

x, k, S, n = symbols("x k S n")
a, b, g, h = symbols("a b g h")
X, T = 1+a*x+b*x**2, 1+g*x+h*x**2


def power2(f, r):
    # f has constant coefficient 1. Only coefficients through x^2 are used.
    return 1+r*(f-1)+r*(r-1)*(f-1)**2/2


def check(expr):
    assert cancel(expr) == 0


def pair(expr):
    p = Poly(expr, x)
    return (p.nth(1), p.nth(2))


# For X_full = w X(x), T_full = s T(x), x=w/(A s).
J = (X+x*diff(X, x))*(T-x*diff(T, x)) + x**2*diff(X, x)*diff(T, x)
L = k*(k-1)*a**2/2+k*a*g
H = (2*S-1)*a*g+(S-1)*(S-2)*g**2/2
coeff = pair(power2(X, k)*T-1-x)+pair(power2(T, S-1)*J-1)
expected = (k*a+g-1, k*b+h+L, 2*a+(S-1)*g, 3*b+(S-2)*h+H)
for actual, target in zip(coeff, expected):
    check(actual-target)

d = k*(S-1)-2
e = k*(S-2)-3
sol = {a:(S-1)/d, g:-2/d}
l0, h0 = factor(L.subs(sol)), factor(H.subs(sol))
check(2*d**2*l0-k*(S-1)*((k-1)*(S-1)-4))
check(d**2*h0+2*(S+1)*(S-1))
sol.update({b:(h0-(S-2)*l0)/e, h:(3*l0-k*h0)/e})
for z in coeff:
    check(z.subs(sol))
print("first coordinate and determinant: 4 symbolic equalities")
print("Cramer substitution: 4 residuals zero")

z1, z2 = pair(T*power2(X, -n))
check(z1-g+n*a)
check(z2-h+n*(b+a*g)-n*(n+1)*a**2/2)
omega = factor(z2.subs(sol))
print("Omega =", omega)
K, R, N = symbols("K R N")
for name, expr in [("d", d), ("e", e), ("a", sol[a]), ("-g", -sol[g]),
                   ("L", l0), ("-H", -h0), ("-b", -sol[b]), ("h", sol[h]),
                   ("Omega", omega)]:
    # Independent sign certificate on the entire shifted nonnegative orthant.
    num, den = factor(expr).as_numer_denom()
    stats = []
    for z in (num, den):
        p = Poly(z.subs({k:K+7, S:R+5, n:N+3}), K, R, N, domain=QQ)
        assert p.TC() > 0 and min(p.coeffs()) > 0
        stats.append((len(p.terms()), p.TC()))
    print(name, "positive: (term count, constant) for numerator/denominator", stats)
print("No specialization of k, S, n in the symbolic checks.")
