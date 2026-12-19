"""G136. Exact jet elimination in QQ(sqrt(2)); no specialization of free parameters."""

from sympy.polys.rings import ring
import sympy as sp

t, Z, R, S, U, B, C, r, s, d, V = sp.symbols("t Z R S U B C r s d V")
P = 1 + 10 * t + 27 * t**2


def raw(orig):
    a = t * (1 + t) * sp.invert(1 + 4 * t, P, t)
    Y1 = 1 + R * t + S * t**2 + 4 * B * t**3
    Y0 = r * t + s * t**2 + 4 * C * t**3
    X2 = 3 * t / 2 + U * t**3 + 2 * B * t**4

    def rem(f):
        return sp.rem(f, P, t)

    q = rem((X2 - a * Y1) * sp.invert(t**2 * (1 + 4 * t), P, t))

    def xpart(T, A, F, m):
        G = rem((F - T - A * t**3 - m * t**4) * sp.invert(t, P, t))
        return T + t * G + A * t**3 + m * t**4

    X1 = xpart(V, d + C + B * (U - B), a * Y0 + q * Y1, B**2 + 2 * C)
    X0 = xpart(0, C * (U - B) + B * d, q * Y0, 2 * B * C)
    x = (
        1
        + t
        + t * Z * X2
        + Z**2 * t**5 * X1
        + Z**3 * t**9 * X0
        + Z**4 * t**13 * C**2 * P**2 / 729
    )
    y = 1 + 4 * t + Z * t**2 * Y1 + Z**2 * t**6 * Y0
    subs = {r: 4 * C / 27, s: 40 * C / 27, d: 20 * C / 27} if orig else {C: 0}
    assert rem(X1 - a * Y0 - q * Y1) == 0 and rem(X0 - q * Y0) == 0
    w = sp.Symbol("w")
    N = X2 * w**3 + X1 * w**2 + X0 * w + C**2 * P**2 / 729 + t**3 * (1 + t) * w**4
    H = w**2 + B * w + C
    assert sp.expand(N.expand().coeff(t, 4) - H**2) == 0
    assert (
        sp.expand((N.expand().coeff(t, 3) - H * (w**2 + (U - B) * w + d)).subs(subs))
        == 0
    )
    return x.subs(subs).expand(), y.subs(subs).expand()


def jets(orig, N=12):
    x, y = raw(orig)

    def A(x, r):
        return Z * x.diff(Z) - r * x, (t * x.diff(t) - 3 * r * x) * P - x * t * P.diff(
            t
        )

    xz, xt = A(x, 3)
    yz, yt = A(y, 2)

    def conv(a, b):
        return [
            (i[0] + j[0], u * v)
            for i, u in sp.Poly(a, t).terms()
            for j, v in sp.Poly(b, t).terms()
            if i[0] + j[0] <= N + 4
        ]

    vals = {}
    for n, c in conv(xz, yt) + conv(-xt, yz):
        vals[n - 4] = vals.get(n - 4, 0) + c
    assert all(sp.expand(v) == 0 for k, v in vals.items() if k < 0)
    return [vals[i].expand() for i in range(N + 1)]


K = sp.QQ.algebraic_field(sp.sqrt(2))
T, *vars1 = ring("R S U B C r s d V", K)


def clean(f):
    return T.from_dict({m: c for m, c in f.items() if c})


def dive(L, idx, eq):
    p = clean(eq)
    a = p.coeff(idx)
    if not a:
        return False
    new = clean(idx - p / a)
    if new.degree(idx) > 0:
        return False
    assert clean(p.compose(idx, new)) == T.zero
    for line in L:
        for k, f in enumerate(line):
            line[k] = clean(f.compose(idx, new))
    print("pivot", idx, len(new), K.to_sympy(a))
    return True


def calc(L, n):
    zero = T.zero
    sol = [6 * T.from_expr(sp.sqrt(2))] + [zero] * n
    pwr = [[T.one] + [zero] * n, sol]
    for j in range(2, 8):
        pwr.append([zero] * (n + 1))

    def coeff(i, h):
        return clean(
            sum(
                w * (j if h else 1) * pwr[j - h][i - k]
                for k in range(i + 1)
                for j, w in enumerate(L[k])
                if j >= h and w
            )
        )

    def setpwr(i):
        for j in range(2, 8):
            pwr[j][i] = sum(sol[k] * pwr[j - 1][i - k] for k in range(i + 1))

    setpwr(0)
    assert not coeff(0, 0) and not coeff(0, 1)
    for i in range(1, n):
        setpwr(i)
        sol[i] = -coeff(i, 1) / 3
        setpwr(i)
        assert not coeff(i, 1)
    setpwr(n)
    return coeff(n, 0)


def solve(orig, N=7):
    F = jets(orig, N)
    L = [[T.from_expr(x) for x in reversed(sp.Poly(j, Z).all_coeffs())] for j in F]
    R, S, U, B, C, r, s, d, V = vars1
    assert F[0].coeff(Z, 2) == sp.Rational(3, 2) and F[0].subs(Z, 0) == 108
    assert dive(L, U, L[0][1] + 18 * T.from_expr(sp.sqrt(2)))
    for line in L:
        for k, f in enumerate(line):
            line[k] = clean(f.compose(S, S + 4 * R + 8 * B / 9))
    pivots = [V, B, C] if orig else [V, B, d, r]
    E = []
    for i in range(1, N + 1):
        q = calc(L, i)
        print(i, "terms", len(q), "degrees", [q.degree(v) for v in vars1], flush=True)
        if i <= len(pivots):
            assert dive(L, pivots[i - 1], q)
        else:
            E.append(q)
    return E


def conclude(orig):
    L = solve(orig, 6 if orig else 9)
    if not orig:
        V1 = vars1[6]
        a, b = [sp.Poly(f.diff(V1).as_expr(), S, domain=K) for f in L[:2]]
        h, k, o = a.gcdex(b)
        assert o.is_one and (h * a + k * b).is_one
        print("Bezout degrees", a.degree(), b.degree(), o.as_expr())
        lin = clean(T.from_expr(h.as_expr()) * L[0] + T.from_expr(k.as_expr()) * L[1])
        val = clean(V1 - lin)
        assert val.degree(V1) <= 0
        L = [L[0] * T.from_expr(b.as_expr()) - L[1] * T.from_expr(a.as_expr())] + [
            clean(f.compose(V1, val)) for f in L[2:]
        ]
    L = [sp.Poly(c.as_expr(), R, S, domain=K) for c in L]
    print("rem", [(f.degree(R), f.degree(S)) for f in L])
    pairs = [(0, 1), (0, 2)] if orig else [(0, 1), (0, 2), (2, 3)]
    for i, j in pairs:
        y = L[i].resultant(L[j])
        g = y if j == 1 else y.gcd(g)
        print(i, j, y.degree(), g.degree())
        if g.degree() == 0:
            break
    assert g.degree() == 0 and g.monic().is_one
    print("gcd = 1")


if __name__ == "__main__":
    for original in [True, False]:
        print("original L" if original else "exceptional L")
        conclude(original)
