"""Exact finite checks for G33-G35b. These are not existence tests for a Keller map."""
from itertools import permutations
from math import gcd
import sympy as sp


def arithmetic():
    count = 0
    for d in range(2, 17):
        for k in range(1, 65):
            c = gcd(d, k)
            m, r = k//c, d//c
            assert gcd(m, r) == 1 and d*m == k*r
            # Number and sizes of the normal orbits in a local k-cycle
            seen, lengths = set(), []
            for i in range(k):
                if i not in seen:
                    j, length = i, 0
                    while j not in seen:
                        seen.add(j)
                        j = (j+d) % k
                        length += 1
                    lengths.append(length)
            assert lengths == [m]*c
            count += 1
    print("G34 local center covers:", count)

    count = 0
    for d in range(2, 13):
        for e in range(1, 25):
            for h in range(2, 25):
                if e % h == 0:
                    continue
                m = e//gcd(e,h)
                candidates = []
                # n is a multiple of d and at most d*e/m by the orbit union.
                for n in range(d, d*(e//m)+1, d):
                    if (n-n//d) + (e//m-1) + (n-1) == 2*n-2:
                        candidates.append(n*m)
                assert candidates == [d*e]
                count += 1
    print("G35 Riemann-Hurwitz arithmetic:", count)


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def switches():
    count = 0
    for s in range(2, 6):
        for a in permutations(range(s)):
            for b in permutations(range(s)):
                p = tuple(x+s for x in a) + b + (2*s,)
                square = tuple(p[p[x]] for x in range(s))
                assert sign(p) == (-1)**s * sign(square)
                count += 1
    print("G35b swaps with one residual label:", count)


def degrees():
    # x=t^4+t and y=[x^(5/2)]_+ in descending powers of t.
    t, x, y = sp.symbols("t x y")
    X = t**4+t
    Y = sum(sp.binomial(sp.Rational(5, 2), k)*t**(10-3*k) for k in range(4))
    # At this end x^(5/2)-Y = c4*x^(-1/2) - t^(-5)/128 + O(t^(-8)).
    c4, c5 = [sp.binomial(sp.Rational(5, 2), k) for k in (4, 5)]
    assert c4/2+c5 == -sp.Rational(1, 128)
    examples = []
    for H in (Y, Y+1, Y+X, -Y):
        assert sp.gcd(X.diff(t), H.diff(t)) == 1
        f = sp.Poly(sp.resultant(X-x, H-y, t), y)
        assert f.degree() == 4 and f.LC() == 1
        # Monic approximate square root from the y-infinity expansion
        a = f.nth(3)/2
        b = sp.expand((f.nth(2)-a**2)/2)
        g = y**2+a*y+b
        assert sp.degree(sp.expand(g.subs({x:X, y:H})), t) == 5
        assert sp.degree(sp.expand(f.diff().as_expr().subs({x:X, y:H})), t) == 15
        examples.append((H, f.as_expr(), g))
    pairs = []
    for i, (H1, f1, g1) in enumerate(examples):
        for H2, f2, g2 in examples[i+1:]:
            I = sp.degree(sp.expand(f1.subs({x:X, y:H2})), t)
            assert I == sp.degree(sp.expand(f2.subs({x:X, y:H1})), t)
            assert I == 2*sp.degree(sp.expand(g1.subs({x:X, y:H2})), t)
            assert I == 2*sp.degree(sp.expand(g2.subs({x:X, y:H1})), t)
            if H1 == Y and H2 == -Y:
                # Tied at order 5: changing the leading sign also changes
                # the sign of x^(-1/2); this is outside G35a.
                assert I == 10 and I % 4 == 2
            else:
                assert I % 4 == 0 and I > 10
            pairs.append(I)
    assert pairs == [20, 28, 10, 28, 20, 28]
    print("G35a polynomial-curve pairs, intersection numbers:", pairs)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    arithmetic()
    switches()
    degrees()
