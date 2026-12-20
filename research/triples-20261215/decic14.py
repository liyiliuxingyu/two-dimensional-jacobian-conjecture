"""G194. Rebuild the arm matrix, point strata, contact constraints and jet checks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb
from pathlib import Path
import sys

from sympy import Matrix, Poly, diag, expand, symbols

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "seven-20261215"))
from fifth10 import prev, details


def graph():
    row = sorted(prev.coarse(5))[15]
    assert row[:4] == (3, 2, 8, 10)
    (z,) = [z for z, s, g, K in details(5, row) if K == 0 and s == 1 and
            tuple(x[2] for u, v, x in z) == (2, 6)]
    assert all(x[0] == x[1] == 1 for u, v, x in z)
    assert z[0][:2] == ((1, 2), (3,))
    assert z[1][:2] == ((1, 2, 2, 2), (1, 3, 3))
    assert 2 < Q(6, 3)+Q(6, 7) < 3
    # T0,T1,A0,A,B,C
    G = diag(-1, -1, -2, -2, -2, -2)
    for i, j in ((0,1), (0,2), (1,3), (1,4), (4,5)):
        G[i,j] = G[j,i] = 1
    six = Matrix([6, 6, 3, 3, 4, 2])
    K = Matrix([-2-w for w in G.diagonal()])
    H = Matrix([1, 2, 0, 1, 1, 0])
    assert G*six == Matrix([3, 7, 0, 0, 0, 0])
    assert six.dot(G*six) == 60 and K.dot(six) == -12
    assert G*H == Matrix([1, 1, 1, 0, 0, 1])
    assert H.dot(G*H) == 3 and H.dot(K) == -3
    kb = K.dot(G.inv()*K)
    assert kb == Q(28,13)
    ranks = [b for b in range(11) if 3-(4-b) <= 2 and 4-b < kb]
    assert ranks == [2,3]
    for b in ranks:
        K2 = 4-b
        square = K2+36
        for c in range(b):
            if (22-c)%3 == 0:
                assert c == 1 and 4*((22-c)//3)+2*c != square
        d = square-22
        if d%2 == 0:
            assert b == 2 and d == 16
            # On each quintic the two multiplicities are equal and sum to at most 5.
            for i in range(5):
                j = 4-i
                if max(2*i,2*j) <= 5:
                    assert 2*i*j > 25-d-2
    print("boundary determinant, projection, ranks", G.det(), kb, ranks)


def strata(squares, edges, C, multiplicities, incidences, steps):
    # Labels 0,1 are the two lines. Each new exceptional receives the next
    # label, whether or not it belongs to the final boundary. C is optional.
    if len(multiplicities) == steps:
        if C is None or any(squares[i] != -2 for i in (0, 1, C)):
            return
        if (0,1) in edges or (0,C) in edges or (1,C) not in edges:
            return
        if any(res != 0 for i,res in enumerate(incidences) if i in (0,1,C)):
            return
        # Each pair stores (meets A, meets B, is C, meets C, multiplicity).
        yield tuple(sorted(multiplicities))
        return
    coeff = [3,4]+[2 if i == C else 0 for i in range(2,len(squares))]
    active = [i for i,a in enumerate(coeff) if a]
    centers = [(i,) for i in active] + [e for e in edges if set(e).intersection(active)]
    for I in centers:
        for birth in (False, True):
            if birth and (C is not None or 1 not in I):
                continue
            m = sum(coeff[i] for i in I)-1-2*birth
            if m < 0 or any(m > incidences[i] for i in I):
                continue
            j = len(squares)
            newC = j if birth else C
            sq = [x-int(i in I) for i,x in enumerate(squares)]+[-1]
            if any(sq[i] < -2 for i in active):
                continue
            pairs = (edges-{I}) | {(i,j) for i in I}
            hits = [x-m*int(i in I) for i,x in enumerate(incidences)]+[m]
            mark = (int(0 in I), int(1 in I), int(birth), int(C in I), m)
            yield from strata(sq, pairs, newC, multiplicities+[mark], hits, steps)


def centers(b):
    profiles = Counter(strata([1,1], {(0,1)}, None, [], [10,10], 3+b))
    assert len(profiles) == 1
    ((typ,count),) = profiles.items()
    if b == 2:
        expect = [(1,1,1,0,4), (1,0,0,1,4), (1,0,0,0,2)] + [(0,1,0,0,3)]*2
    else:
        expect = [(1,1,0,0,6), (0,1,1,0,1), (0,0,0,1,1),
                  (0,1,0,0,3)] + [(1,0,0,0,2)]*2
    assert typ == tuple(sorted(expect))
    assert sum(comb(r[-1],2) for r in typ) + 19-b == 36
    assert sum(r[-1] for r in typ if r[0]) == 10
    print("b, labeled center histories, multiplicities", b,count,sorted(r[-1] for r in typ))


def jets(b):
    delta = 19-b
    j = 2*delta+1-10
    cap = 80-2*j
    allowed = {(i,k) for i,k in product(range(11),repeat=2) if 10*i+8*k <= cap}
    assert max(i+k for i,k in allowed) == b+1
    u,T = symbols("u T")
    a,d,c = symbols("a d c")
    t = {(i,h): symbols("v%d%d" % (i,h)) for i in range(1,6) for h in range(6-i)}
    t[1,0] = c
    for k in range(6-b,6):
        p = {3:T**3*(T-a)*(T-d), 4:T**4*(T-a), 5:T**5}[k]
        pk = expand(p).coeff(T,k)
        root = p + sum(v*u**i*T**h for (i,h),v in t.items())
        prod = Poly(root**2,u,T)
        assert expand(prod.nth(1,k)-2*pk*c) == 0
        if k >= 4:
            assert 2+k < 8 and (1,k) not in allowed
        else:
            assert {h for i,h in allowed if i == 1 and h >= k} == {3}
        # Following c=0, no weight below the required threshold survives.
        if b == 2:
            assert (2,2) not in allowed and prod.nth(2,2).subs(c,0) == t[1,1]**2
            assert max(2*i+h for i,h in allowed) < 8
        else:
            for cell in ((4,0),(2,2)):
                i,h = cell
                assert cell not in allowed
                assert prod.nth(i,h).subs(c,0) == t[i//2,h//2]**2
            assert max(i+h for i,h in allowed) < 6
    print("delta, odd threshold, residual weight", delta,j,cap)


def norm():
    # G189c. Distance d from S_0 to H, over the special fiber t=0.
    # The two distances before discarding the outer branch are 2 and 3
    # inside the minimal chain. Additional components are allowed.
    for delta in (13,14):
        cap = 60-2*(2*delta+1-6)
        assert cap <= 18 and (cap-10)//6 <= 1 and cap//6 <= 3
    for d in range(1,5):
        assert min(4*d-d,2*d) > 1
    assert min(10-4,5) > 1
    print("G189c norm inequalities passed")


if __name__ == "__main__":
    graph()
    for b in (2,3):
        centers(b)
        jets(b)
    norm()
