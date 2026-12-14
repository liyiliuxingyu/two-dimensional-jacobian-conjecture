"""Necessary conditions only. C13 descent along the monodromy-invariant clusters."""
from fractions import Fraction
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Assertions are required")


def invariant_paths(r, e, chars):
    """Yield (m, path) for a *given* characteristic sequence. Not a realization test.

    Each row is (current size, number of exterior contacts counted with order,
    characteristic label, absolute separation order, zero-child size).
    A terminal zero-child size is 0 or 1. P is integral at every step.
    """
    assert 2 <= r and 2 <= e
    g, prev = r, r
    for c in chars:
        assert prev < c and gcd(g, c) < g
        g, prev = gcd(g, c), c
    assert g == 1
    b = chars[0]
    # All smaller labels enforce a common divisor on child sizes.
    def descend(i, P, limit):
        c = chars[i]
        A = r*e - (r+c)*P
        if A <= 0:
            return
        unit = r // gcd(r, *chars[:i])
        def check(s, zero):
            L = s*(r+c)-r
            sep = Fraction(A, L)
            if (s*c) % r:
                return None
            if zero % unit or (s-zero) % (unit*sep.denominator):
                return None
            if zero > 1 and i == 0:  # b cannot have a repeated root
                return None
            # If the only available next label is b, each nonzero child
            # splits into singletons. At least one size must be possible.
            a = sep.denominator
            if i == 1:
                for t in range(unit, (s-zero)//a+1, unit):
                    exterior = P+(s-t)*sep
                    child = (r*e-(r+b)*exterior)/(t*(r+b)-r)
                    order = (a*child).denominator
                    if child > sep and (t % order == 0 or (t-1) % order == 0):
                        break
                else:
                    return None
            return (s, P, c, sep, zero)
        # L | rA or L | cA. Enumerate the possible s, keeping the exact test.
        for zero in (0, 1):
            for s in range(2, min(limit, (c*A+r)//(r+c))+1):
                if ((c if zero else r)*A) % (s*(r+c)-r):
                    continue
                row = check(s, zero)
                if row:
                    yield [row]
        # Internal zero-child. Recover the parent size by division.
        for j, nxt in product(range(i), range(P+1, e)):
            h = nxt-P
            den = A-(r+c)*h
            if den <= 0:
                continue
            for path in descend(j, nxt, limit-1):
                t = path[0][0]
                s, rem = divmod(A*t-r*h, den)
                if rem or not t < s <= limit:
                    continue
                row = check(s, t)
                if row and row[3] < path[0][3]:
                    assert (s-t)*row[3] == h
                    yield [row]+path
    for i, c in enumerate(chars):
        if c > r*(e-1)+1:
            break
        for path in descend(i, 0, (r*e)**(i+1)):
            M = path[0][0]
            m, rem = divmod(M, r)
            if rem or m*c > M*(e-1)+1:
                continue
            if i == 0:
                n = m*(r+b)-1
                if (e*r) % n and (e*b) % n:
                    continue
            yield m, path


def run():
    # G8: a direct divisor check, independent of the path recursion.
    for e, b, expected in ((15, 13, set()), (21, 9, {2})):
        ms = {m for m in range(1, (e*b+1)//(2+b)+1)
              if any(u % ((2+b)*m-1) == 0 for u in (2*e, e*b))}
        assert ms == expected
        print("G8: e=", e, "b=", b, "allowed m:", sorted(ms))
    assert not list(invariant_paths(2, 5, (3,)))
    assert any(m == 1 for m, _ in invariant_paths(6, 5, (10, 13)))
    assert any(m == 2 for m, _ in invariant_paths(2, 3, (3,)))
    assert any(m == 1 for m, _ in invariant_paths(3, 9, (4,)))
    # For (4;10,c) and e <= 8, one more odd index beyond the cutoff
    # represents all later coefficients that cannot label any node.
    for e in range(2, 9):
        pairs = {(m, path[0][2]) for c in range(11, max(14, 4*(e-1)+4), 2)
                 for m, path in invariant_paths(4, e, (10, c))}
        assert pairs == (set() if e <= 7 else {(1, 13)}), (e, pairs)
        print("r=4 b=10 e=", e, "surviving (m, first label):", sorted(pairs))


if __name__ == "__main__":
    run()
