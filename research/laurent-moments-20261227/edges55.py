"""Exact Laurent bracket on two monomials. Classifier and a separate
two-direction elimination on the lattice of monomials, G2741 to G2752."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd


def classify(A, d, b, f, g):
    if f == 0:
        if g == 0:
            return b == 0
        if g == 1:
            return b != d
        return b % g == 0 and b // g > d and (b // g - d) % A == 0
    if f == 1:
        return g == 0
    if b == 0:
        return g == 1 and d % A != 0 and f * d % A == 0
    if g == 0:
        return b > 0 and A % f == 0 and (d + A // f) % b == 0
    if g == 1:
        v = A + b * f
        return v > 0 and d > b and f * (d - b) % v == 0 and (d - b) % v != 0
    return False


def bracket(U, V):
    out = Counter()
    for (a, r), c in U.items():
        for (i, j), w in V.items():
            out[a+i, r+j-1] += c*w*(a*j-r*i)
    return {t: s for t, s in out.items() if s}


def solve(A, d, b, f, g):
    U = {(-A, f): 2, (b, g): -3}
    (a, r), (l, s) = U
    for sign in (1, -1):
        # A V-monomial hits the requested output with the first summand.
        # Its second output prescribes the next monomial. The determinant
        # there is affine along the walk. Compute its only possible zero.
        if sign < 0:
            (a, r), (l, s) = (l, s), (a, r)
        step = l-a, s-r
        def source(j):
            return d-a + j*step[0], 1-r + j*step[1]
        def second(j):
            i, k = source(j)
            return U[l, s]*(l*k-s*i)
        v, diff = second(0), second(1)-second(0)
        if v != 0 and (not diff or v % diff or -v // diff < 0):
            continue
        last = -v // diff if v else 0
        V = {}
        want = Q(1)
        for j in range(last+1):
            i, k = source(j)
            first = U[a, r]*(a*k-r*i)
            if k < 0 or not first:
                break
            V[i, k] = want/first
            want = -second(j)*V[i, k]
        else:
            assert want == 0
            assert bracket(U, V) == {(d, 0): 1}
            return V
    return {}


if __name__ == "__main__":
    tested = Counter()
    successes = Counter()
    long = (0, None)
    for A, d, f, g in product(range(1, 17), range(1, 13), range(9), range(9)):
        for b in range(1-A, 17):
            case = A, d, b, f, g
            key = (b > 0)-(b < 0), min(f, 2)
            tested[key] += 1
            V = solve(*case)
            assert bool(V) == classify(*case), case
            if V:
                successes[key] += 1
                if len(V) > long[0]:
                    long = len(V), case
    print("b sign, min(f,2), all, with explicit mate")
    for key in sorted(tested):
        print(*key, tested[key], successes[key])
    print("Total", sum(tested.values()), "positive", sum(successes.values()))
    print("Longest constructed mate", long)
    # Independently scan the congruence in G2738 over one exact period.
    count = hits = 0
    for A in range(1, 42):
        for e in range(1, A+1):
            if A % e:
                continue
            for m in range(1, 25):
                step = e*m // gcd(e, m)
                for d in range(1, 25):
                    left = any(l % e == 0 and l % A and (l+A+d) % m == 0
                               for l in range((-A-d) % m, A*m // gcd(A,m), m))
                    right = d % gcd(e, m) == 0 and not (step % A == 0 and d % gcd(A, m) == 0)
                    assert left == right, (A, e, m, d)
                    count += 1
                    hits += left
    print("Congruences", count, "positive", hits)
