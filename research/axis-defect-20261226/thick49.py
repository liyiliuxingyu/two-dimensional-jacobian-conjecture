"""G2035-G2047. Compute the quotient inside Laurent polynomials.
All coefficients rational or in Q[l]/(l^2-c), c<0. No inverse series
for z, determinant formula, or selection of light columns in direct().
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd


def add(p, k, v):
    b = p.get(k, 0) + v
    if b:
        p[k] = b
    else:
        p.pop(k, None)


def multiply(A, B, e, c):
    P = {}
    for (i, j, k), a in A.items():
        for (s, t, h), b in B.items():
            if i+s < e:
                add(P, (i+s, j+t, (k+h) % 2), a*b*(c if k+h == 2 else 1))
    return P


def direct(e, m, r, terms, c=None):
    # terms = F/v^(mr)-1 in actual (z,v,l) coordinates
    assert all(0 < i and j >= -m*r and k in range(1+int(bool(c)))
               for i, j, k in terms)
    assert c is None or c < 0
    one = {(0, 0, 0): Q(1)}
    coeff, H, w = Q(1), one, {}
    for a in range(1, e):
        coeff *= (Q(1, r)-a+1)/a
        H = multiply(H, terms, e, c)
        for (i, j, k), x in H.items():
            add(w, (i, j+m, k), coeff*x)
    # An independent power check in the original variables
    P = dict(w)
    P[0, m, 0] = Q(1)
    T = one
    for _ in range(r):
        T = multiply(T, P, e, c)
    assert T == {(0, m*r, 0): 1, **{(i, j+m*r, k): x
                for (i, j, k), x in terms.items() if i < e}}

    pivots = {}
    degree = 2 if c else 1

    def insert(column):
        while column:
            index = min(column)
            coeff = column[index]
            if index not in pivots:
                pivots[index] = {k: b/coeff for k, b in column.items()}
                return
            for k, b in pivots[index].items():
                add(column, k, -b*coeff)

    # Keep all v^n z^i w^j with j >= 1, n >= 0 via their negative parts.
    H = one
    for a in range(1, e):
        H = multiply(H, w, e, c)
        for s in range(e-a):
            terms0 = [(i+s, j, k, x) for (i, j, k), x in H.items()
                      if i+s < e and j < 0]
            for n in range(max((-j for i, j, k, x in terms0), default=0)):
                for l in range(degree):
                    insert({(j+n, i, (k+l) % 2): x*(c if k+l == 2 else 1)
                            for i, j, k, x in terms0 if j+n < 0})
    assert len(pivots) % degree == 0
    return len(pivots)//degree


def light(e, m, r, k, s):
    total = 0
    for h in range(min(s, e)):
        b = 1+(e-1-h)//s
        weights = sorted(k*i+m*j for i, j in product(range(b), range(r)))
        total += k*comb(b, 2)-sum(weights[:b])
    return total


if __name__ == "__main__":
    samples = 0
    for e, r, m in product(range(2, 9), range(2, 6), range(1, 4)):
        for s in sorted({1, 2, 3, e}):
            for k in range(1, m*r+1):
                a = direct(e, m, r, {(s, -k, 0): 1})
                assert a == light(e, m, r, k, s)
                samples += 1
    print("binomial lattice cases", samples)
    for s in range(1, 5):
        a = direct(2*s, 1, 2, {(s, -2, 0): 1})
        b = direct(3*s, 2, 2, {(s, -3, 0): 1})
        assert a == s and b == 4*s
        print("two cusps: s, rho, tau", s, (a, b), (2*a, 2*b-3*s))
    # G479: F=(z-v^g)^2+v^(2g+N). Normalize the constant by 1+v^N.
    # As an O-module, scaling t_* by a unit does not change the length.
    for g in (3, 5, 7, 9, 11, 15):
        N = (g+1)//2
        # No z^i in a retained column has i>5. After extracting v^(-ig),
        # omitted v orders >5g do not affect any negative part.
        F = {(i, N*j-i*g, 0): (-1)**j * (-2 if i == 1 else 1)
             for i in (1, 2) for j in range(1+5*g//N)}
        a = direct(6, 1, 2*g, F)
        assert a == 15*(g-1)
        print("six: g, rho, tau", g, a, 2*a)
    # G2043-47: test admissible leading jets with varied tails.
    # Tails need not have been extended to an actual map.
    count = 0
    for g in (4, 5, 8, 9, 10, 12, 15, 18, 24, 36, 42):
        for m in (1, 2, 3, 6):
            if gcd(g, 6) % m:
                continue
            h = g//m
            a, N = g-1, g-3
            correction = {2: 2*m+10, 3: 6}.get(h, max(0, 7-h))
            for sign, extra in ((1, 0), (-1, 1)):
                F = {(1, -a, 0): 2, (2, -2*a, 0): 1,
                     (2, N-2*a, 0): 1, (2, N-2*a, 1): sign,
                     (3, N-3*a, 1): sign}
                if extra:
                    F[2, N+1-2*a, 0] = -2
                    F[3, N+1-3*a, 0] = 3
                    F[4, -2*g, 0] = -1
                b = direct(7, m, 2*h, F, 1-g)
                assert b == 21*(a-m)+correction, (g, m, sign, b)
                count += 1
            print("seven: g, m, h, rho, tau", g, m, h, b, 2*b-7*(m-1))
    print("sevenfold jets verified", count)
