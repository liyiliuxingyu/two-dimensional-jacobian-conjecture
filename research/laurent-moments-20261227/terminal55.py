"""G2873-2891. Exact angular lattice on the monomial torus and gcd tests.
The model is an input. These are not enumerations of Keller pairs.
"""
from math import gcd
from itertools import product


def divisors(x):
    return (k for k in range(1, x + 1) if x % k == 0)


def cycles(t):
    waste = set(t)
    ans = []
    while waste:
        x = a = next(iter(waste))
        size = 0
        while x in waste:
            waste.remove(x)
            size += 1
            x = t[x]
        assert x == a
        ans.append(size)
    return sorted(ans)


def torus(p, q, m, L, g, d):
    # Angles (k/J, l/J) of (s,w) at T^(1/d)=D/A_0=1.
    E = (p + q) * L
    J = E * m - L
    raw = set()
    for k in range(J):
        l = -E * k % J
        if (L * k + m * l) % (J * d) == 0:
            raw.add((k, l))
    # Explicit quotient by the g rotations of (s,w).
    rep = {}
    for k, l in sorted(raw):
        if (k, l) in rep:
            continue
        for z in range(g):
            j = z * (J // g)
            pt = ((k+j) % J, (l-E*j) % J)
            assert pt in raw and pt not in rep
            rep[pt] = (k, l)
    assert set(rep) == raw and len(raw) == J // d
    shifts = []
    for U, D in [(0, 1), (1, 0)]:
        # L*u+m*v=d*U*J, E*u+v=D*J on the universal cover.
        u = m * D - d * U
        v = D * J - E * u
        assert L*u + m*v == d*U*J
        perm = {}
        for (k, l), a in rep.items():
            b = rep[((k+u) % J, (l+v) % J)]
            assert perm.setdefault(a, b) == b
        shifts.append(perm)
    ell = J // g
    h = gcd(L, m)
    a, b = shifts
    assert all(a[b[x]] == b[a[x]] for x in a)
    assert cycles(a) == [ell // h] * (h // d)
    assert cycles(b) == [ell // d]
    return len(a), h // d


def main():
    rows = nontrivial = fractions = lifts = split = squares = 0
    points = 0
    for p, q in product(range(3, 10), range(2, 9)):
        if p <= q or gcd(p, q) != 1:
            continue
        for m, L in product(range(1, 11), repeat=2):
            R = (p+q)*m
            J = (R-1)*L
            for g in divisors(gcd(p*q, R-1)):
                if gcd(g, L) != 1 or (p % g and q % g):
                    continue
                ell, rest = divmod(J, g)
                assert rest == 0
                h = gcd(ell, m)
                assert h == gcd(L, m)
                M, rest = divmod(p*q*m*L, g)
                assert rest == 0 and M > ell
                assert (M - ell)*g == L*(p*q*m-R+1)
                for d in divisors(h):
                    n, c = torus(p, q, m, L, g, d)
                    assert M == (M-ell) + (ell - ell//d) + n
                    rows += 1
                    points += n
                    nontrivial += g > 1
                    fractions += d > 1
                    lifts += g > 1 and d > 1
                    split += c > 1
                    for D0 in divisors(h):
                        if D0 % d:
                            continue
                        assert n % (D0//d) == c % (D0//d) == 0
                        assert L % D0 == M % (D0**2) == 0
                        squares += 1
    print("p>q>=2, p<=9, gcd=1; 1<=m,L<=10; all admissible g,d")
    print("angular systems", rows, "quotient points", points)
    print("g>1", nontrivial, "d>1", fractions, "both", lifts, "multiple D-cycles", split)
    print("admissible (system,D0) square tests", squares)
    assert min(nontrivial, fractions, lifts, split) > 0
    print("OK: finite checks of the monomial model and arithmetic only")


if __name__ == "__main__":
    main()
