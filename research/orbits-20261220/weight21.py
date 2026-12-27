"""G374-376. Rational checks of root-difference lengths and matching weights."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial
from collections import Counter
import sympy as sp

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def hilbert(n, common):
    # Restrict the initial forms of e1,...,e(n-2) to two root differences.
    x = sp.symbols("x:{}".format(n - 2))
    roots = (x[0], x[0] if common else x[1]) + x
    assert len(roots) == n
    polys = [sum(sp.prod(subset) for subset in combinations(roots, j))
             for j in range(1, n-1)]
    basis = sp.groebner(polys, *x, order="grevlex", domain=sp.QQ)
    assert basis.is_zero_dimensional
    initial = [p.LM(order=basis.order).exponents for p in basis.polys]
    # Enumerate the staircase with no degree cutoff.
    start = (0,) * len(x)
    assert start not in initial
    todo = [start]
    seen = {start}
    while todo:
        m = todo.pop()
        for i in range(len(x)):
            v = m[:i] + (m[i]+1,) + m[i+1:]
            if v not in seen and not any(
                    all(a >= b for a, b in zip(v, g)) for g in initial):
                seen.add(v)
                todo.append(v)
    counts = Counter(map(sum, seen))
    z = sp.Symbol("z")
    series = sp.Poly(sp.prod(sum(z**a for a in range(j)) for j in range(1, n-1)), z)
    assert {i: int(series.nth(i)) for i in range(series.degree()+1)} == counts
    assert len(seen) == factorial(n-2)
    return len(seen)


def pairings(points):
    if not points:
        yield ()
    else:
        for j in range(1, len(points)):
            for tail in pairings(points[1:j] + points[j+1:]):
                yield ((1 << points[0]) | (1 << points[j]),) + tail


def verify(m, k):
    s, t = 2*k, m-2*k
    trials = [p for sub in combinations(range(m), s) for p in pairings(sub)]
    assert len(trials) == comb(m, s) * factorial(s) // (2**k * factorial(k))
    weights = {5: 1, 10: 1, 9: -1, 6: -1}
    theta = Q(1, s-1)
    d0 = Q(comb(s, 2), comb(t, 2))
    alpha = (1-theta)/4-Q(k, t)+Q(comb(k, 2), comb(t, 2))
    rows = []
    for p in trials:
        mask = sum(p)
        z = sum(b for e, b in weights.items() if mask & e == e)
        w = sum(weights.get(e, 0) for e in p)
        rows.append((p, mask, z, w))
    nz = nr = zw = 0
    for p, mask, z, w in rows:
        r = w - theta*z
        nz += z*z
        nr += r*r
        zw += z*r
        z0 = w0 = z1 = w1 = a = b = 0
        for q, other, v, u in rows:
            if not mask & other:
                z0 += v
                w0 += u
                a += 1
            elif (mask & other).bit_count() == k and (
                    all((e & mask).bit_count() == 1 for e in q) and
                    all((e & other).bit_count() == 1 for e in p)):
                z1 += v
                w1 += u
                b += 1
        assert (a == 0) == (t < s) and b == 2**k * comb(t, k)*factorial(k)
        assert z0 == a*d0*z and w0 == theta*z0
        assert z1 == b*(alpha*z-r/4) and w1 == -Q(b*z, t)
    assert nz > 0 and zw == 0 and (nr == 0) == (k == 1)
    assert nr == 4*(Q(1, t)+theta*alpha)*nz
    print("degree", m, "edges", k, "matchings", len(rows), "d0", d0,
          "alpha", alpha, "norm ratio", nr/nz)
    return len(rows)**2


def main():
    for n in range(3, 8):
        print("n", n, "overlap", hilbert(n, True),
              "disjoint", hilbert(n, False) if n >= 4 else "absent")
    total = sum(verify(m, k) for m in range(4, 10) for k in range(1, m//3+1))
    print("ordered pairs tested", total)
    # In (376a) retaining both tests is strictly stronger on formal integers.
    # We do not assume that these numbers come from an actual plane curve.
    examples = []
    for k in range(2, 10):
        for c in range(1, 6):
            for m in range(max(4*k, 1+(2+c)*k), 60):
                t = m-2*k
                theta = Q(1, 2*k-1)
                d0 = Q(comb(2*k, 2), comb(t, 2))
                alpha = (1-theta)/4-Q(k, t)+Q(comb(k, 2), comb(t, 2))
                for h in range(0, 10):
                    for delta in range(c+1, 120):
                        b, A = 2*delta-h, 2*delta-2*c
                        if b < 6:
                            continue
                        X = h+2*c-theta*c
                        Y = h+2*c-A*d0-4*c*alpha
                        rhs = 4*c*c*(Q(1,t)+theta*alpha)
                        if X > 0 and Y > 0 and X*Y < rhs:
                            examples.append((m, k, c, h, delta, X, Y, rhs))
                            break
                    if examples:
                        break
                if examples:
                    break
            if examples:
                break
        if examples:
            break
    assert examples
    print("formal witness (m,k,c,h,delta,X,Y,rhs)", examples[0])


if __name__ == "__main__":
    main()
