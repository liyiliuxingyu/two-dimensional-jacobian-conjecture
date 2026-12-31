"""Check formulas in G6116-6127 by exact identities and finite tests."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from collections import Counter
import sympy as sy


def gamma(M, b):
    return Q((M-b)*(M-b-1), b*(b-1))


def pair_square(M, b, e, d):
    return (1 - Q(2*(M-1), b) + Q((M-1)*(M-2), b*(e-1)**2)
            * (d-1 + Q((e-d)**2, b-d)))


def check_markers():
    n = 0
    for blocks in range(3, 10):
        for kept in range(2, blocks):
            # By symmetry fix the first set and average over the second.
            for d in range(1, 6):
                b, e = d*blocks, d*kept
                tests = [d*sum(v < kept for v in s)
                         for s in combinations(range(blocks), kept)]
                for M in (b, b+1, 2*b, 5*b):
                    g = 1 - Q(2*(M-1)*sum(tests), e*e*len(tests))
                    g += Q((M-1)*(M-2)*sum(z*(z-1) for z in tests),
                           (e*(e-1))**2*len(tests))
                    assert g == pair_square(M, b, e, d)
                    assert g >= gamma(M, b)
                    assert (g == gamma(M, b)) == (d == 1)
                    n += 1
    return n


def paths(t, last=0, part=()):
    if t == 1:
        yield part
    else:
        for u in range(last+1, 14):
            g = gcd(t, u)
            if g < t:
                yield from paths(g, u, part + ((t, u),))


def nodes(e, steps):
    b, group = e, 0
    result = []
    for t, u in reversed(steps):
        child = gcd(t, u)
        scale, odd = divmod(b, 1+child*u)
        if odd or gcd(scale, t) != 1:
            return
        b = scale*(1+t*u)
        group = gcd(group, scale)
        result.append((t, u, scale, b, group))
    return result[::-1]


def check_tree(t, e, rows, M):
    B = rows[0][3] if rows else e
    assert B <= 1+t*(e-1) and (1+t*(e-1)-B) % 2 == 0
    last = rows[-1][1] if rows else 0
    pair = (gamma(M, e)-1)*(1+last)
    single = Q(1+last, e)
    cut, prev = 0, B
    cost = Q(1, (e-1)*B)
    for w, u, scale, b, group in rows:
        assert b == prev*(1+w*cut) and e % group == 0
        mu = Q(w*(u-cut), b)
        assert mu == Q(1, scale) - Q(1, prev)
        cost += mu*Q((e-group)*(b-e), (e-1)**2*(b-group))
        pair -= w*(u-cut)*(pair_square(M, b, e, group)-1)
        single -= mu
        cut, prev = u, scale
    assert single == Q(1, B)
    assert pair == (M-1)*((M-2)*cost - Q(2, B))
    cap = (M-1)*(Q(M-2, e-1) - Q(M, B))
    assert pair <= cap
    assert (pair == cap) == (not rows or (len(rows) == 1 and prev == 1))
    if len(rows) == 1:
        assert cost == Q(e-1+prev*last**2*(t-1), B*(e-1)**2)
    if e == 2:
        assert pair == Q((M-1)*((M-2)*t-2), t+1)
    if M <= t+2:
        assert pair < t*t


def check_free_parameters():
    M, b, s, r, k, a, c, x, h = sy.symbols("M b s r k a c x h")
    D = (M-1)*(M-2)
    def equal(left, right):
        assert sy.cancel(left-right) == 0
    equal(1 - 2*(M-1)*(s*r/b)/(s*r) +
          D*(s*(s-1)*r*(r-1)/(b*(b-1)))/(s*(s-1)*r*(r-1)),
          (M-b)*(M-b-1)/(b*(b-1)))
    T = M/k + b*a**2
    equal(x**2/b + k*(c+a*x)**2/M,
          c**2/T + (x+b*a*c/T)**2*(1/b + k*a**2/M))
    equal((a+h-1)*((a+h-2)*a-2*h)-(a+h)*a**2,
          (h-3)*a**2+(h**2-5*h+2)*a-2*h*(h-1))


check_free_parameters()
print("Mixed markers, quadratic minimum and equality test: rational identities")
print("Block averages checked:", check_markers())
counts = Counter()
for t in range(1, 18):
    for steps in paths(t):
        for e in range(2, 251):
            rows = nodes(e, steps)
            if rows is None:
                continue
            B = rows[0][3] if rows else e
            for M in (max(B, e+2), B+5, 2*B+11):
                check_tree(t, e, rows, M)
                counts[len(rows)] += 1
for e, steps in [(116, ((8,4),(4,38),(2,115))),
                 (1666, ((8,4),(4,10),(2,13)))]:
    rows = nodes(e, steps)
    assert rows is not None
    B = rows[0][3]
    for M in (B, B+5, 2*B+11):
        check_tree(8, e, rows, M)
        counts[len(rows)] += 1
print("Numerical paths by number of nodes (including three sheet tests each):",
      sorted(counts.items()))
assert {0, 1, 2, 3} <= counts.keys()
for a in range(3, 101):
    T = a+3+(a+1)*a**2
    lower = (T+1)//2 - 2
    for c in {3, 4, lower-1, lower, lower+1}:
        assert (2*c*c >= (c-2)*T) == (c >= lower)
print("Necessary lower bounds at a=3,5:", [(a+4+(a+1)*a**2)//2-2 for a in (3,5)])
print("No geometric realizability assumed for the numerical paths.")
