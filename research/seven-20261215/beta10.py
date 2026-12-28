"""G135. Work in Q[parameters]. Two line configurations, exact jet obstruction."""

import sympy as sp
from sympy import Rational as Q

a, b, z, w, u, v, t = sp.symbols("a b z w u v t")
r0, r1, r2, s0, s1, s2, q0, q1, q2, f, g, h, m, n = sp.symbols(
    "r0 r1 r2 s0 s1 s2 q0 q1 q2 f g h m n"
)


def planes(tri):
    R = r0 + r1 * a + r2 * a * a
    S = b * a * R if tri else s0 + s1 * a + s2 * a * a
    T = b * b * a * a * (R - b * a) if tri else 0
    G = w**3 + R * w * w + S * w + T
    q = q0 + q1 * a + q2 * a * a
    P = z**3 - w**3 - 3 * b * z * w - b**3
    U = z * z + z * (a * w + b * a * a) + a * a * w * w - b * w + b * b * a
    assert sp.rem(P - U * (z - a * w - b * a * a), a**3 - 1, a) == 0

    def avg(pol):
        # Mean over the three cube roots of unity.
        return sum(x for (i,), x in sp.Poly(pol, a).terms() if i % 3 == 0)

    Y = sp.expand((m * z + n * w) * P + avg(a * a * G * U))
    X = sp.expand(
        (f * z + g * w + h * w * w) * P + avg((a * a * w + q) * a * a * G * U)
    )

    def loc(pol, i):
        # Multiply by (u^3 v)^i after z=u^-3 v^-1, w=u^-2 v^-1.
        return sp.expand(
            sum(
                c * u ** (3 * i - 3 * j - 2 * k) * v ** (i - j - k)
                for (j, k), c in sp.Poly(pol, z, w).terms()
            )
        )

    return sp.expand(loc(X, 6) / u**6), sp.expand(loc(Y, 5) / u**4), loc(P, 3)


def detjets(tri, N, sub):
    # Multiplication and logarithmic derivatives preserve total-degree cutoffs.
    def make(poly):
        D = {}
        for (i, j), c in sp.Poly(
            poly.subs({h: 0, m: 0, **({} if tri else {b: 0})}), u, v
        ).terms():
            if i + j <= N:
                d = c.subs(sub, simultaneous=True).subs({} if tri else {b: 0}).expand()
                if d:
                    D[i, j] = d
        return D

    x, y, p = map(make, planes(tri))

    def cross(x, y, op):
        r = {}
        for (i, j), c in x.items():
            for (k, l), d in y.items():
                if i + j + k + l > N:
                    continue
                mul = op(i, j, k, l)
                if mul:
                    r[i + k, j + l] = r.get((i + k, j + l), 0) + mul * c * d
        return {ij: c.expand() for ij, c in r.items()}

    def der(x, r, n):
        return cross(x, p, lambda i, j, k, l: (i - k if r == 0 else j - l) - n)

    def mul(x, y):
        return cross(x, y, lambda *args: 1)

    pos = mul(der(x, 0, 3), der(y, 1, 2))
    neg = mul(der(x, 1, 3), der(y, 0, 2))
    return {
        ij: (pos.get(ij, 0) - neg.get(ij, 0)).expand() for ij in pos.keys() | neg.keys()
    }


init = {h: 0, m: 0, n: 1, q1: Q(3, 2) - r2, f: Q(3, 8), q0: -r1 - b}
sub = {**init, g: Q(9, 8) - 3 * r1 / 4, q2: r0 / 2 - Q(9, 4)}


def shifted(J, center, k, d):
    return sp.factor(
        sum(
            sp.binomial(i, d) * c * sp.expand(center ** (i - d)).coeff(t, k + 3 - i - j)
            for (i, j), c in J.items()
            if 3 <= i + j <= k + 3 and i >= d and c
        )
    )


def same(expr, rhs):
    assert sp.expand(expr - rhs) == 0, (expr, rhs)


def solvejets(tri):
    print("triangle" if tri else "concurrent")
    x, y, p = planes(tri)
    for c in [x, y, p]:
        sp.Poly(c.subs({h: 0, m: 0}), u, v)
    for c, along in zip([x, y, p], [1 + (q1 + r2) * v + f * v**2, 1 + n * v, 1]):
        same(c.subs({h: 0, m: 0}).subs(u, 0), along)
    lead = detjets(tri, 3, init)
    same(
        sum(c * u**i * v**j for (i, j), c in lead.items()),
        3 * u**3
        + (r0 - 2 * q2) * u**2 * v
        + (2 * g + 3 * r1 / 2) * u * v**2
        + 3 * v**3 / 8,
    )
    J = detjets(tri, 7, sub)
    same(
        sum(c * u**i * v**j for (i, j), c in J.items() if i + j <= 3),
        3 * (u + v / 2) ** 3,
    )
    center = -Q(1, 2)
    for k in range(1, 5):
        F, H, L = [shifted(J, center, k, d) for d in (0, 1, 2)]
        print(k, "F H L:", F, H, L)
        if k == 1:
            red = {r1: Q(9, 4), r2: Q(9, 8)}
            assert sp.Matrix([F, H]).jacobian([r1, r2]).det().is_nonzero
        elif k == 2 and tri:
            red = {r0: 0, b: Q(3, 16)}
            same(F, 3 * r0 / 16)
            same(H, -3 * (48 * b + 44 * r0 - 9) / 128)
        elif k == 2:
            red = {s1: 9 * r0 / 8 - Q(27, 32), s2: 3 * r0 / 16 + Q(27, 64)}
            assert sp.Matrix([F, H]).jacobian([s1, s2]).det().is_nonzero
        elif tri:
            same(F, Q(27, 512))
            print("incompatible constant:", F)
            return
        elif k == 3:
            red = {r0: Q(27, 16), s0: Q(945, 1024)}
            same(H + 8 * F, (-48 * r0 + 81) / 256)
            same(sp.diff(F, s0), Q(1, 8))
        else:
            same(F, Q(81, 1024))
            print("incompatible constant:", F)
            return
        same(F.subs(red), 0)
        same(H.subs(red), 0)
        J = {ij: c.subs(red).expand() for ij, c in J.items()}
        center -= L.subs(red) * t**k / 9
        print("parameters", red, "center", center.expand())
        same(shifted(J, center, k, 2), 0)


if __name__ == "__main__":
    for triangle in [True, False]:
        solvejets(triangle)
