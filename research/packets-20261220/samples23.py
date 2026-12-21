"""Finite controls and counterchecks. None of the accepted integers assert existence."""
from math import gcd
from hashlib import sha256
from fractions import Fraction as Fr
from collections import Counter
from itertools import combinations_with_replacement
from sympy import symbols, cancel, diff
from cylinder23 import recursor, face

if not __debug__:
    raise RuntimeError("Enable assertions")


def orders(mx, P=1, Q=0, seq=()):
    r = seq[-1] if seq else 1
    while Q+r*(r*P-Q) <= mx:
        d = r*P-Q
        yield seq+(r,), P+d, Q+r*d
        yield from orders(mx, P+d, Q+r*d, seq+(r,))
        r += 1


def check_layers(R, P, Q):
    # Derive the layer data again from the linear formulas in G419.
    ds = []
    for i, r in enumerate(R):
        ds.append(r+sum((r-R[h])*x for h, x in enumerate(ds)))
    assert 1+sum(ds) == P and sum(i*j for i, j in zip(ds, R)) == Q
    assert gcd(P, Q) == 1
    assert Q == R[-1]*P-ds[-1]
    for r, x in set(zip(R, ds)):
        assert P == Fr(x, r)+sum(Fr(a*b, max(a, r)) for a, b in zip(R, ds))
    return tuple(ds)


def controls():
    z = symbols("z")
    for f in range(2, 9):
        for a in range(1, 5):
            F, H = -z*(z**f-1), (z**f-1)**a
            assert cancel(diff(F, z)-Fr(f+1, f*a)*F*diff(H, z)/H-1) == 0
    print("28 face identities")
    layers = 0
    for k in range(1, 7):
        for rs in combinations_with_replacement(range(1, 8), k):
            P, Q = 1, 0
            for r in rs:
                D = P*r-Q
                P, Q = P+D, Q+r*D
            check_layers(rs, P, Q)
            layers += 1
    print("order lists", layers)
    total = 0
    for P in range(2, 13):
        for g in range(1, 9):
            for M in range(g*P, 101):
                h = lambda a: Fr((M-a)*(M-a-1), a*(a-1))
                v = Fr((M-1)*(M-2*P), g*P*(P-1))
                assert 1+v == 1+(h(P)-1)/g
                assert 1+v-h(g*P) == (M-1)*(M-2)*(Fr(1, g*P*(P-1))-Fr(1, g*P*(g*P-1))) >= 0
                total += 1
    print("disk projection identities", total)


def digest(rows):
    return sha256(("\n".join(map(str, sorted(rows)))+"\n").encode()).hexdigest()


def probe():
    split, _ = recursor()
    sample = []
    for B in range(2, 42):
        for D in range(2, 96):
            n = B//gcd(B, D)
            for l in range(n, B, n):
                if not face(B, D, l):
                    continue
                for T, Z, M in split(B, D, l):
                    if 0 < T < M:
                        sample.append((B, D, l, T, Z, M))
    assert len(sample) == 3390 and len({a[:3] for a in sample}) == 275
    print("T>0 and M>T, B=2..41 delta=2..95, 275 starts, 3390 records", digest(sample))
    assert split(5, 15, 4) == {(0, 0, 13), (1, 1, 8), (2, 2, 9), (3, 3, 4)}
    print("5 15 4", sorted(split(5, 15, 4)))
    selected = []
    tested = 0
    for seq, P, Q in orders(46):
        k = len(seq)
        check_layers(seq, P, Q)
        for phi in range(2, 92//Q+1):
            B, D = Q*phi, P*phi
            for v in range(1, phi):
                l = v*Q
                if l < 2:
                    continue
                tested += 1
                for T, Z, M in split(B, D, l):
                    if T and M >= max(T+2*k, P):
                        selected.append((B, D, l, seq, T, Z, M, M-T-2*k))
    assert tested == 7194 and len(selected) == 17908
    print("double axes, B<=92, starts", tested, "records", len(selected), digest(selected))
    print("phi<=5", sorted(Counter(gcd(a[0], a[1]) for a in selected
                                    if gcd(a[0], a[1]) <= 5).items()))
    for cond in [lambda a: True, lambda a: len(set(a[3])) > 1, lambda a: len(a[3]) >= 5]:
        print("first", min(filter(cond, selected)))
    print("only G419 parameters, cylinder rules and displayed filters were used")


if __name__ == "__main__":
    controls()
    probe()
