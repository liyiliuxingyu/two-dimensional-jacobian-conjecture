"""Exact local checks for G1 and G2. No enumeration of Keller maps."""
from sympy import I, Poly, Rational, cancel, diff, expand, gcd, resultant, symbols

z, w, s, L, P = symbols("z w s L P")


def order(poly, var):
    q = Poly(poly, var)
    assert not q.is_zero
    return min(i for (i,) in q.monoms())


def local_intersection(a, b, x=z, y=w):
    """Require a unit leading coefficient and no other common point on x=0."""
    assert Poly(a, y).LC().subs(x, 0) != 0
    common = gcd(Poly(a.subs(x, 0), y), Poly(b.subs(x, 0), y))
    assert common.monic().as_expr() == y ** common.degree()
    return order(resultant(a, b, y), x)


def check(r, k, e, H, f, g, expected):
    # The four examples use a smooth chart (ell=1).
    m, M = k, r*k
    assert expand(f.subs(z, 0) - w**M) == 0
    assert expand(g.subs(z, 0) - H.subs(s, w**m)) == 0
    jac = diff(f, z)*diff(g, w) - diff(f, w)*diff(g, z)
    unit = cancel(jac/z**(e-1))
    assert unit.is_polynomial(z, w) and unit.subs({z: 0, w: 0}) != 0
    assert r in (2, 4)
    beta = [order(expand(H-H.subs(s, root*s)), s)
            for root in (-1, I, -I) if root**r == 1]
    assert len(beta) == r-1
    R = resultant(s**r-L, P-H, s)
    A = cancel(R.subs({L: f, P: g}) / z**e)
    assert A.is_polynomial(z, w)
    tau = local_intersection(R, diff(R, P), L, P) - r + 1
    mu = local_intersection(f, g)
    nu = local_intersection(f, diff(f, w)) - M + 1
    delta = mu - e*k
    iz = order(A.subs(z, 0), w)
    af = local_intersection(f, A)
    tau_a = local_intersection(A, diff(A, w)) - iz + 1
    weight = min(M*i+j for i, j in Poly(A, z, w).monoms())
    D = (e-1)*M + 1
    assert tau == sum(beta)-r+1 and nu == D-mu
    assert iz == m*(tau-1)+1 and af == r*delta
    assert tau_a == (tau-1)*(delta-k)
    assert weight == sum(min(D, m*b) for b in beta)-M+1
    assert af-weight == sum(max(0, D-m*b) for b in beta)-r*nu >= 0
    assert delta >= max(k, (r-1)*min(beta)*k//r-k+1)
    values = (mu, nu, delta, tau, tau_a, iz, af, weight, af-weight)
    assert values == expected
    print(f"r={r}, k={k}, e={e}, beta={sorted(beta)}", values)


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check(2, 1, 2, s**3, z+w**2, w**3+3*z*w/2,
          (3, 0, 1, 2, 0, 2, 2, 2, 0))
    y = z+w**3
    g = y**2/2 + w**3*y - w**6/6
    check(2, 2, 3, 4*s**3/3, w*y, g,
          (8, 1, 2, 2, 0, 3, 4, 3, 1))
    check(4, 1, 3, 4*s**6/3+32*s**7/21, w*y,
          g+w*y**2+2*w**4*y/3-w**7/7,
          (8, 1, 5, 16, 60, 16, 20, 16, 4))
    # The final example changes only the second characteristic exponent.
    # The conjugate difference of order 11 now exceeds D=9.
    extra = w**5*y**2/(-3) + 2*w**8*y/7 - w**11/11
    h11 = -Rational(1, 3)+Rational(2, 7)-Rational(1, 11)
    check(4, 1, 3, 4*s**6/3+h11*s**11, w*y, g+extra,
          (8, 1, 5, 20, 76, 20, 20, 18, 2))
    print("G1/G2: four local examples passed")


if __name__ == "__main__":
    verify()
