"""Exact finite checks of G5940--5942 and G5959--5960. No series numerics."""
import sympy as s

u, h, z = s.symbols("u h z")
X0, Y0 = u**6 + u, u**4


def matrix(X, Y, n, m):
    terms = ([-Y.diff(u)*u**i for i in range(n-1)]
             + [X.diff(u)*u**i for i in range(m+1)])
    return s.Matrix([[v.expand().coeff(u, i) for v in terms]
                     for i in range(m+n)])


for X, Y in [(X0, Y0), (u**6, Y0), (u**6+u**2, u**4+u**2),
             (u**6+2*u**3+u, u**4+u**2-2*u),
             (u**7+u**4+2*u, u**3+1)]:
    n, m = s.degree(X, u), s.degree(Y, u)
    A = matrix(X, Y, n, m)
    g = s.degree(s.gcd(X.diff(u), Y.diff(u)), u)
    assert n+m-A.rank() == g
    print("degrees", n, m, "nullity", g, "det", A.det())

A = matrix(X0, Y0, 6, 4)
assert A.det() != 0
J = A.inv()
X, Y = X0, Y0
for k in range(1, 7):
    err = (X.diff(u)*Y.diff(h) - Y.diff(u)*X.diff(h)-6).expand().coeff(h, k-1)
    t = -J*s.Matrix([err.coeff(u, i) for i in range(10)])/k
    dx = sum(c*u**i for i, c in enumerate(t[:5]))
    dy = sum(c*u**i for i, c in enumerate(t[5:]))
    if k == 1:
        assert dx == 9*u**2 and dy == 6
    X += h**k*dx
    Y += h**k*dy
    print("jet", k, dx, dy)
E = s.Poly((X.diff(u)*Y.diff(h) - Y.diff(u)*X.diff(h)-6).expand(), h)
assert all(E.nth(k) == 0 for k in range(6))
print("normal determinant = 6 mod h^6")

B, C = z**2+1, z**4+z**2+1
A4, A6 = (z+1)*B, (z+1)*C
H = (z+1)**2*B**5-h**5*C**3
assert s.expand(A4**5-h**5*A6**3-(z+1)**3*H) == 0
assert s.expand(z**12*H.subs(z, 1/z)-H) == 0
H1 = s.Poly(H.subs(h, s.Rational(1, 10)), z, domain=s.QQ).monic()
assert H1.degree() == 12 and H1.is_sqf
assert s.gcd(H1, s.Poly(z*(z-1)*A4*A6, z)).degree() == 0
U = (-s.Poly(A6, z, domain=s.QQ)*s.invert(s.Poly(A4**2, z, domain=s.QQ), H1)/100)
U = s.Poly(U, z, domain=s.QQ).rem(H1)
assert (U**5 * s.Poly(A6, z) + 1).rem(H1).is_zero
assert (10*U**3 * s.Poly(A4, z) + 1).rem(H1).is_zero
norm = s.resultant(H1.as_expr(), u-U.as_expr(), z)
assert s.Poly(norm, u).degree() == 12 and s.Poly(norm, u).is_sqf
print("h=1/10: 12 simple ratios, 12 different parameters, 6 unordered pairs")
print("h=0: H =", s.factor(H.subs(h, 0)))
print("all exact checks passed")
