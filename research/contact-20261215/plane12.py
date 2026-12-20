"""Exact determinant and four scalings in G163h-i."""
import sympy as s


def gaps(generators):
    # Once min(generators) consecutive integers occur there can be no more gaps.
    found = {0}
    missing = []
    n = 1
    while n <= min(generators) + (missing[-1] if missing else 0):
        if any(n-j in found for j in generators):
            found.add(n)
        else:
            missing.append(n)
        n += 1
    return missing


def verify():
    U, Z, V, j, e, m, n, B, C, D, t, u = s.symbols("U Z V j e m n B C D t u")
    r = s.I
    a, d = 1-r, 1+r
    k, l = -d*j/2, -a*j/2
    Y = V**2-Z+e*U
    X = V**3-3*Z*V+U*(a*U**2+d*Z)+j*U*V+k*U**2+l*Z+m*V+n*U

    def diff(poly, var):
        return s.diff(poly, var)+s.diff(poly, V)*{U: -4*U**3-2*B*U-C, Z: 2*Z}[var]

    J = s.expand(diff(X, U)*diff(Y, Z)-diff(X, Z)*diff(Y, U))
    K = s.rem(J, Z**2-V-U**4-B*U**2-C*U-D, Z).expand()
    assert K.coeff(V, 2) == s.expand(-12*U**3+(4*j-6*e)*Z-6*B*U-3*C+4*d)
    for (vpow, upow, zpow), _ in s.Poly(K, V, U, Z).terms():
        assert vpow <= 2
        if vpow < 2:
            assert 4*vpow+upow+2*zpow < 8 or (upow and 4*vpow+upow+2*zpow == 8)
    conditions = [3*e**2/(4*T)-j*e/(2*T)+m*T+n+(-3*T+d)*eps*B/2
                  for eps, T in [(1, 1), (-1, r)]]
    constants = s.solve(conditions, [m, n])
    K = s.expand(K.subs(constants).subs(j, 3*e/2))
    assert s.expand(constants[m].subs(j, 3*e/2)-r*B/2) == 0
    assert s.expand(constants[n].subs(j, 3*e/2)-a*B) == 0
    K = s.expand(K.subs({B: 0, C: 4*d/3}))

    def leading(K, exponent, order, expected):
        scaled = s.expand(K.subs({U: t**order*u, V: t**(-exponent),
                                  Z: t**(-exponent//2)})*t**(2*exponent-3*order))
        assert s.Poly(scaled, t) and s.expand(scaled.subs(t, 0)-expected) == 0
        print("G163i", s.Rational(order, exponent), expected)

    leading(K, 4, 1, -12*u**3-6*d*e*u)
    K = K.subs(e, 0)
    expected = (-12*V**2*U**3+V*(12*d*U**4+12*a*U**2*Z+8*d**2*U+4*d*D)
                -(12*U**3+5*d)*Z-3*a*U**2)
    assert s.expand(K-expected) == 0
    leading(K, 6, 2, -12*u**3+4*d*D)
    leading(K.subs(D, 0), 2, 1, -12*u**3+12*a*u**2+8*d**2*u-5*d)
    assert s.expand(8*d**2+4*a**2) == 8*r
    for gen in [(5, 6), (6, 8, 9)]:
        print("G163h-i", gen, gaps(gen))
        assert len(gaps(gen)) == 10


if __name__ == "__main__":
    verify()
