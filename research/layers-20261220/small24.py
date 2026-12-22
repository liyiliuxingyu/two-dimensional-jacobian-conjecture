"""Independent truncated-centre enumeration for G453, using exact phases and valuations."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import gcd


def centres(axis, phase):
    e, R, h, leading = axis
    G = gcd(leading, R)
    assert 1 <= leading < e and gcd(G, e) == 1
    # For the comparison of two coincident linear orbits, keep a distinct
    # second coefficient. A scaled constant is just a formal nonzero symbol.
    for i in range(R//G):
        terms = {Q(leading, R): (phase[0], Q(leading*i, R) % 1)}
        if leading == 1 and e == 3:
            terms[Q(2, R)] = (phase[1], Q(2*i, R) % 1)
        yield terms, Q(e, R), h*G


def candidate(axes, shared):
    cells = [entry for i, axis in enumerate(axes) for entry in
             centres(axis, (0 if shared else i, 10+i))]
    exponents = sorted(set().union(*(x[0] for x in cells)))
    values = set()
    for i, (a, width, weight) in enumerate(cells):
        v = width*weight
        for j, (b, w, d) in enumerate(cells):
            if i == j:
                continue
            slope = next((s for s in exponents if a.get(s) != b.get(s)), None)
            if slope is None or slope >= min(width, w):
                return None
            v += d*slope
            if v > 3:
                return None
        values.add(v)
        if len(values) > 1:
            return None
    r = values.pop()
    if r not in (2, 3) or gcd(int(r), *(h for _, _, h, _ in axes)) != 1:
        return None
    # At the first true split compute every root multiplicity, keeping
    # the zero root when it occurs. No use of the layer recurrence.
    allowed = True
    for slope in exponents:
        weights = Counter()
        for a, _, d in cells:
            weights[a.get(slope)] += d
        if len(weights) > 1:
            j, f = slope.numerator, slope.denominator
            W = f*int(r)-j*sum(weights.values())
            assert W > 0
            allowed = any(j*mu % W == 0 for mu in weights.values())
            break
    pattern = tuple(sorted((e, R, gcd(R, l), h) for e, R, h, l in axes))
    return allowed, (int(r), pattern)


def main():
    possible = [(e, R, h, l) for e in (2, 3) for R in range(1, 14)
                for h in (1, 2, 3) for l in range(1, e)
                if not (R == 1 and l == 2)]
    survivors, rejected = set(), set()
    count = 0
    for k in (1, 2, 3):
        for axes in combinations_with_replacement(possible, k):
            # Early stop by the sum of self and cross contributions at
            # the first centre. Tied coefficients can only increase these.
            e, R, h, l = axes[0]
            v = h*(l + Q((e-l)*gcd(R, l), R))
            v += sum(u*min(Q(l*s, R), d) for _, s, u, d in axes[1:])
            if v > 3:
                continue
            count += 1
            same = k == 2 and Q(l, R) == Q(axes[1][3], axes[1][1])
            for shared in ((False, True) if same else (False,)):
                answer = candidate(axes, shared)
                if answer:
                    allowed, row = answer
                    (survivors if allowed else rejected).add(row)
    assert survivors == {
        (2, ((2, 1, 1, 1),)),
        (3, ((2, 2, 1, 2),)),
        (3, ((2, 1, 1, 1), (2, 1, 1, 1))),
        (3, ((3, 1, 1, 1),)),
        (3, ((3, 2, 2, 1),)),
    }
    for r, pattern in sorted(survivors):
        boundary = gcd(r, sum(R*h for e, R, G, h in pattern))
        assert boundary == 1
        assert 2-boundary-r+sum((e-1)*h for e, R, G, h in pattern) == 0
    print("G453 tables after first-centre lower bound:", count)
    print("r, axes (e, R, G, h)")
    for x in sorted(survivors):
        print(x)
    print("Rejected at first split")
    for x in sorted(rejected):
        print(x)


if __name__ == "__main__":
    main()
