"""G190: necessary intersection classes for the single piece in row 37."""
from itertools import product, combinations
from math import comb


def inner(u, v):
    return sum(a*b for a, b in zip(u, v))


def weighted_parts(h, last=(0, 0)):
    if not h:
        yield []
    for s in range(1, h+1):
        for l in range(1, h//s+1):
            if (l, s) >= last:
                for tail in weighted_parts(h-l*s, (l, s)):
                    yield [(s, l)]+tail


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in compositions(n-i, k-1):
                yield (i,)+tail


def delta(l, v):
    return 1+3*l*(l-1)-(inner(v, v)-sum(v))//2


def possibilities(l, b):
    for first in range(2*l+1):
        for m in compositions(6*l-2*first, 4):
            if b == 3 and m[0]+m[1] != 2*l:
                continue
            v = (first,)+m+((2*l-first,) if b == 4 else ())
            de = delta(l, v)
            if de < comb(l, 2) or (l == 1 and de != 0):
                continue
            if l in (2, 3, 5) and (2*de % (l-1) or (1+2*de//(l-1)) % l == 0):
                continue
            yield v


def contact(a, v, b, w):
    if a > b:
        return contact(b, w, a, v)
    i = 6*a*b-inner(v, w)
    if i < a*b+min(a, b):
        return False
    if (a, b) == (2, 3):
        if i > min(3*(2*delta(a, v)+1), 2*(delta(b, w)+1)):
            return False
    if a == 1:
        de = delta(b, w)
        if 2*de < (b-1)*(i-1):
            return False
        if b in (2, 3) and i % b and 2*de != (b-1)*(i-1):
            return False
    return True


def blocks(s, cap):
    # Each triple is (number of components, U.D, U.K) for one singular point.
    options = [(s-1, s-1, 0)] if s >= 2 else []
    if s == 4:
        options += [(1, 2, 0), (1, 1, 1)]
    yield (0, 0, 0)
    for count, hits, order in options:
        if count <= cap:
            for a, d, k in blocks(s, cap-count):
                yield (count+a, hits+d, order+k)


def check(b):
    mu = (2, 1, 1, 1, 1)+(0,)*(b-3)
    nu = (0, 1, 1, 0, 0) if b == 3 else (1, 0, 0, 0, 0, 1)
    F = tuple(4*m+2*n-1 for m, n in zip(mu, nu))
    vs = {l: list(possibilities(l, b)) for l in range(1, 6)}
    out = set()
    for part in weighted_parts(5):
        cap = b-len(part)
        if cap < 0 or sum(s for s, l in part) > 8-b:
            continue
        for rows in product(*(vs[l] for s, l in part)):
            indexed = [(l, v) for (s, l), v in zip(part, rows)]
            if any(not contact(a, v, c, w) for (a, v), (c, w) in combinations(indexed, 2)):
                continue
            residual = tuple(F[i]-sum(s*row[i] for (s, l), row in zip(part, rows))
                             for i in range(len(F)))
            hits = [-inner(residual, v) for v in rows]
            for p in product(*(blocks(s, cap) for s, l in part)):
                count, wanted, order = zip(*p)
                if sum(count) <= cap and list(wanted) == hits and sum(order) == sum(residual):
                    info = tuple((s, l, delta(l, v), 6*l*l-inner(v, v), c, d)
                                 for (s, l), v, c, d in zip(part, rows, count, hits))
                    inter = tuple(6*a*c-inner(v, w) for (a, v), (c, w)
                                  in combinations(indexed, 2))
                    out.add((info, inter))
    print("b_R", b, "(s,l,delta,square,c,hits), then intersections")
    for i in sorted(out):
        print(i)
    return out


if __name__ == "__main__":
    assert check(3) == {
        (((1, 1, 0, 0, 0, 0), (1, 4, 9, 21, 0, 0)), (6,)),
        (((1, 5, 14, 33, 0, 0),), ())}
    assert check(4) == {
        (((1, 1, 0, 0, 0, 0), (1, 4, 8, 20, 0, 0)), (6,)),
        (((2, 1, 0, 0, 1, 1), (1, 3, 4, 10, 0, 0)), (5,))}
