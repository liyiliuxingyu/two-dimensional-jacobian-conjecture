"""Exact cross-checks for G195a–e. Geometry is proved in pencil14.md."""
from sympy import (Function, cancel, diff, expand, symbols, zeros)


def check_lattice():
    # Plane followed by five finite and three infinite blowups (single axis).
    # H has multiplicity two at the first point. J only passes through
    # the first of the three base points at infinity.
    def pair(v, w):
        assert len(v) == len(w) == 9
        return v[0] * w[0] - sum(x*y for x, y in zip(v[1:], w[1:]))

    line = (1, 0, 0, 0, 0, 0, 1, 1, 1)
    cubic = (3, 2, 1, 1, 1, 1, 1, 1, 1)
    jline = (1, 0, 1, 1, 0, 0, 1, 0, 0)
    first = (0, 0, 0, 0, 0, 0, -1, 1, 0)
    second = (0, 0, 0, 0, 0, 0, 0, -1, 1)
    section = (0, 0, 0, 0, 0, 0, 0, 0, -1)
    axis = (15, 7, 5, 5, 3, 3, 5, 5, 5)
    pencil = (3, 2, 1, 1, 0, 0, 1, 1, 1)
    canonical = (-3,) + (-1,)*8
    boundary = [section, line, cubic, second, first, jline]
    graph = zeros(6)
    for i in range(6):
        graph[i, i] = -1 if i == 0 else -2
    for i, j in [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5)]:
        graph[i, j] = graph[j, i] = 1
    for i, v in enumerate(boundary):
        assert pair(pencil, v) == int(i == 0)
        assert pair(axis, v) == 5 * int(i == 0)
        for j, w in enumerate(boundary):
            assert pair(v, w) == graph[i, j]
    assert pair(pencil, pencil) == 0 and pair(pencil, canonical) == -2
    assert pair(pencil, axis) == 6 and pair(axis, axis) == 33
    assert pair(axis, canonical) + 33 == 2 * 14 - 2
    print("G195a: boundary graph, pencil and single axis verified")


t, a, b = symbols("t a b")
g = t**2 + a*t + b


def J(i, j, L, N):
    return (j * (t*g*diff(L, t) - (3*g + 2*t*diff(g, t))*L)*N
            - i * (t*g*diff(N, t) - (2*g + t*diff(g, t))*N)*L)


def check_identities():
    p, q, h, eta, R = [Function(name)(t) for name in ("p", "q", "h", "eta", "R")]
    u = symbols("u")
    X = p*u**4/(t**3*g**2)
    Y = q*u**3/(t**2*g)

    def jac(x, y):
        return diff(x, t)*diff(y, u) - diff(y, t)*diff(x, u)

    K = J(4, 3, p, q)
    assert cancel(jac(X, Y)*t**6*g**4 - K*u**6) == 0
    P3 = 4*eta*p + h*(t*g*diff(p, t) - (3*g + 2*t*diff(g, t))*p)
    Q2 = 3*eta*q + h*(t*g*diff(q, t) - (2*g + t*diff(g, t))*q)
    assert expand(3*q*P3 - 4*p*Q2 - K*h) == 0
    M5 = J(3, 3, P3, q) + J(4, 2, p, Q2)
    multiplier = 6*eta - (5*g + 3*t*diff(g, t))*h + t*g*diff(h, t)
    assert expand(M5 - K*multiplier - t*g*h*diff(K, t)) == 0
    assert expand(q*J(1, 3, t**2*g*R, q) - t**2*g*J(4, 3, q*R, q)) == 0
    print("G195c,e: Jacobian identities verified for arbitrary functions")


def check_top_coefficients():
    p = sum(c*t**i for i, c in enumerate(symbols("p0:4")))
    q = sum(c*t**i for i, c in enumerate(symbols("q0:2")))
    eps = symbols("epsilon")
    for r in range(5):
        h = sum(c*t**i for i, c in enumerate(symbols("h0:5")[:r+1]))
        eta = ((5*g + 3*t*diff(g, t))*h - t*g*diff(h, t) - 5*eps*t**2)/6
        P3 = 4*eta*p + h*(t*g*diff(p, t) - (3*g + 2*t*diff(g, t))*p)
        expected = (5-r)*h.coeff(t, r) - (5*eps if r == 0 else 0)
        assert expand(P3).coeff(t, r+5) == expand(4*p.coeff(t, 3)*expected/6)
        if r == 0:
            Q2 = 3*eta*q + h*(t*g*diff(q, t) - (2*g + t*diff(g, t))*q)
            assert expand(Q2.subs({t: 0, h: eps}) - eps*b*q.subs(t, 0)/2) == 0
    for j in range(3):
        N = sum(c*t**i for i, c in enumerate(symbols("n0:3")[:j+1]))
        expected = (3*j - 9)*N.coeff(t, j)*q.coeff(t, 1)
        assert expand(J(4, 3, N, q)).coeff(t, j+3) == expected != 0
    for d, ell in [(5, 3), (6, 4)]:
        assert (d + ell)//d <= 1 and (3*(d+ell))//d <= 5
        assert d % 2 or not (d + ell) % 2
    print("G195c-e: top coefficients, degree bounds and parity verified")


if __name__ == "__main__":
    check_lattice()
    check_identities()
    check_top_coefficients()
