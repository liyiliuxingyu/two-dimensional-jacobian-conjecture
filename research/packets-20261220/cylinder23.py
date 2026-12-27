"""Necessary conditions only. Direct recursion on the t=0 side, G430-433.
Outputs (number of zero lines, weighted zero count, degree to the target).
"""
from functools import cache
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def combine(left, right, mult):
    return {(a+x, b+mult*y, c+z) for a, b, c in left for x, y, z in right}


def face(m, J, ell):
    """Return (G,j,f,W); use primitive state coordinates."""
    d = gcd(m, J)
    n, r = m//d, J//d
    if ell < 2 or ell % n or ell % m == 0:
        return None
    G = gcd(r, ell-1)
    u, v, f = r//G, ell//n, (ell-1)//G
    if f > m:
        return None
    j, W = u*v, u*d
    assert gcd(j, f) == 1 and W == m*j-f*J and ell*W == m*j
    return G, j, f, W


def weights(m, J, ell, z, arr):
    G, j, f, W = face(m, J, ell)
    assert z+f*sum(arr) == m and len(arr) <= G
    assert z or f > 1
    assert (z*j-W) % f == 0
    data = ((z*j-W)//f,)+tuple(a*j-W for a in arr)+(-W,)*(G-len(arr))
    assert sum(data) == 0 and all(data)
    A = gcd(*data)
    L = sum(x for x in data if x > 0)
    return data, A, L, G, L >= A*G


def recursor(p=3, q=2):
    """The fixed ratio p:q is common to all nodes of a recursion."""
    assert p > q > 1 and gcd(p, q) == 1
    S = p+q

    @cache
    def subtree(m, J, ell0, m0):
        assert m > 0 and J > 0
        # ell0/m0 is the preceding width divided by the preceding E.
        t = S*m-1
        s = t//gcd(t, J)
        out = set()
        if p % s == 0 or q % s == 0:
            assert J > m and p*q*m*J % t == 0
            out.add((0, 0, p*q*m*J//t))
        if m % J == 0:
            assert not out
            return frozenset()
        n = m//gcd(m, J)
        for ell in range((m*ell0//(m0*n)+1)*n, S*m, n):
            out.update(split(m, J, ell))
        return frozenset(out)

    @cache
    def split(m, J, ell):
        args = face(m, J, ell)
        if args is None or ell >= S*m:
            return frozenset()
        G, j, f, W = args

        def child(a, zero):
            if a == 0:
                return {(0, 0, 0)}
            I = a*j-W
            if zero:
                assert I % f == 0
                I //= f
            if I == -a:
                return {(1, a, 0)}
            if I <= 0:
                return set()
            assert I < J and a < m
            return subtree(a, I, ell, m)

        # Only admit multiplicities for which the whole subtree survives.
        # At f=1 choose a root as the origin before distributing the others.
        pieces = {}
        for a in range(1, min(m-1, m//f)+1):
            options = child(a, False)
            if options:
                pieces[a] = options
        if not pieces:
            return frozenset()
        out = set()

        def walk(z, rest, lower, chosen, rows):
            if rest == 0:
                if j*z % W == 0 and all(j*a % W == 0 for a in chosen):
                    return  # homogeneous polynomial solution
                if weights(m, J, ell, z, chosen)[-1]:
                    out.update(rows)
                return
            if len(chosen) == G:
                return
            for a, opt in pieces.items():
                if lower <= a <= rest:
                    walk(z, rest-a, a, chosen+(a,), combine(rows, opt, f))

        for z in range(m % f, m, f):
            if z == 0 and f == 1:
                continue
            rows = child(z, True)
            if rows:
                walk(z, (m-z)//f, 1, (), rows)
        return frozenset(out)

    return split, subtree


if __name__ == "__main__":
    from envelope23 import narrowed
    split, sub = recursor()
    # One typical terminal and the degree test at infinity.
    assert sub(1, 2, 6, 4) == {(0, 0, 3)}
    for m, J, ell, z, arr, expect in [
        (4, 20, 6, 1, (1, 1, 1), False),
        (10, 30, 4, 2, (2, 3, 3), False),
        (4, 8, 3, 2, (2,), True),
    ]:
        test = weights(m, J, ell, z, arr)
        assert test[-1] is expect
        print("face", m, J, ell, test)
    rows = narrowed()
    assert len(rows) == 8
    for _, B, D, T, M, ell, lo, hi in rows:
        got = split(B, D, ell)
        print("cylinder", B, D, ell, "needed", T, (lo, hi), M, "possible", sorted(got))
        assert not any(t == T and lo <= w <= hi and deg == M for t, w, deg in got)
    print("eight immersion rows excluded")
