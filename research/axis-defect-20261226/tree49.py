"""G2073-82. Reconstruct Puiseux contacts and orbit pair intersections.
Input uses actual root trees; the arithmetic tests are necessary only.
The new code fixes z. Compare against the preceding volume fixing t.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"slice-differences-20261226"))
from cycles48 import cycles


def integer(x):
    assert x.denominator == 1, x
    return int(x)


def cusp_conductor(R, chars):
    g, s = R, 1-R
    for j in chars:
        b = gcd(g, j)
        s += j*(g-b)
        g = b
    assert g == 1
    return s


def make_tree(roots, e, r, chars, R, indices, contact):
    """Build a tree of (positive height, children) and leaves (0, sigma).
    contact lists r contacts measured against a fixed incoming conjugate.
    """
    levels = sorted({h for h in contact if h is not None} | set(chars), reverse=True)
    powers = sorted(set().union(*roots))

    def node(q, kids):
        return (q, tuple(sorted(kids))) if len(kids) > 1 else (kids[0] if kids else None)

    def tail(c, h, sigma):
        if c == 1:
            return Q(0), sigma
        j = next(i for i in indices if Q(i, R) > Q(h, r) and i % c)
        b = gcd(c, j)
        subtree = tail(b, Q(j*r, R), sigma)
        return sigma*(1+Q(j, R))-e, (subtree,)*(c//b)

    def walk(ids, base, prev, place):
        if place == len(levels):
            assert len(ids) == 1
            return None
        h = levels[place]
        K = 1+Q(h, r)
        N = len(ids)
        q = (e-K*base)/(K*N-1)
        assert q > prev
        groups = {0: ids}
        for power in powers:
            if power <= prev or power > q:
                continue
            temp = {}
            for i in ids:
                temp.setdefault(roots[i].get(power, 0), []).append(i)
            if len(temp) > 1:
                assert power == q
                groups = temp
                break
        sigma = base+N*q
        prior = Q(R, r)*sum(a is None or a >= h for a in contact)
        post = Q(R, r)*sum(a is None or a > h for a in contact)
        count = prior*(K*N-len(groups))-post*(K*N-1)
        c = gcd(R, *(j for j in indices if r*j <= R*h))
        assert count >= 0 and post in (0, c)
        kids = [tail(c, h, sigma)]*integer(count/c) if count else []
        for subset in groups.values():
            child = walk(subset, base+(N-len(subset))*q, q, place+1)
            if child:
                kids.append(child)
        return node(q, kids)

    return walk(list(range(len(roots))), Q(0), Q(0), 0)


def branches(tree, R):
    """Track orbit sizes and all ordered pair sums without listing all leaves."""
    leaves, sums = [], Counter()

    def visit(tree, orbit):
        q, kids = tree
        if not q:
            leaves.append((integer(orbit*kids/R), orbit))
            return [len(leaves)-1]
        a = (q*orbit).denominator
        fixed = 0
        blocks = []
        for shape, copies in Counter(kids).items():
            if shape[0]:
                assert shape[0] > q
            fixed += copies % a
            for i in range(copies//a):
                blocks.append((a, visit(shape, orbit*a)))
            for i in range(copies % a):
                blocks.append((1, visit(shape, orbit)))
        assert fixed <= 1
        ids = []
        for l, sub in blocks:
            for i in sub:
                x = leaves[i][1]
                for j in ids:
                    add = q*(x*leaves[j][1]//orbit)
                    sums[i,j] += add
                    sums[j,i] += add
                for j in sub:
                    sums[i,j] += q*((l-1)*x*leaves[j][1]//(l*orbit))
            ids.extend(sub)
        return ids

    visit(tree, 1)
    return leaves, sums


def test(roots, e, r, chars, R, indices, contact, verbose=False):
    m = len(roots)//r
    tree = make_tree(roots, e, r, chars, R, indices, contact)
    leaves, I = branches(tree, R)
    old = cycles(r, e, m, 1, roots, chars, R, contact)
    assert Counter(leaves) == old, (old, leaves, tree)
    conductor = cusp_conductor(R, indices)
    for i, (k, h) in enumerate(leaves):
        c = integer(I[i,i])-h+1
        assert c >= 0 and c % 2 == 0
        row = [integer(I[i,j]) for j in range(len(leaves))]
        assert sum(row) == (0 if None in contact else e*h)+(conductor-1)*k
        assert all(x > 0 for j, x in enumerate(row) if i != j)
        if verbose:
            print("k, axis, individual delta, ordered sums", k, h, c//2, row)
    return 1


def cases():
    count = 0
    for s, m in product(range(1, 10), (1, 2)):
        if m == 1:
            roots = [{Q(s, 2):i} for i in (-1, 1)]
            e = 2*s
        else:
            roots = [{}]+[{Q(s, 3):i} for i in (1, 2, 3)]
            e = 3*s
        count += test(roots, e, 2, [3], 2, [3], [None, 3])
        for R, p in product(range(1, 7), range(1, 11)):
            if R > 1 and (p < R or gcd(R, p) != 1):
                continue
            h = min(3, Q(2*p, R))
            # At equality pick a different leading coefficient.
            count += test(roots, e, 2, [3], R, [p] if R > 1 else [], [h]*2)
        for h in range(4, 10):
            count += test(roots, e, 2, [3], 2, [3], [3, h])
    print("two cusps and power substitutions", count)

    count = 0
    for e, r in product(range(2, 6), range(2, 7)):
        z = [{Q(1, r):i+1} for i in range(r)]
        n = r*(e-1)+1
        count += test(z, e, r, [n], r, [n], [None]+[n]*(r-1))
        for R, p in ((1,1), (1,8), (2,5), (3,4), (7,17)):
            count += test(z, e, r, [n], R, [p] if R > 1 else [],
                          [min(n, Q(p*r, R))]*r)
        for a in (2, 3, 4):
            count += test(z, e, r, [n], a*r, [a*n, a*n+1],
                          [n]*(r-1)+[n+Q(1, a)])
    print("rank-one germs, including contacts past the last exponent", count)

    count = 0
    for g in (3, 5, 7, 9, 11):
        r, a, b = 2*g, 3*g, 4*g+1
        roots = [{Q(1, g):i,Q(g+5, 4*g):j}
                 for i, j in product(range(1, g+1), (-1, 1))]
        count += test(roots, 6, r, [a,b], r, [a,b],
                      [None]+[b]*(g-1)+[a]*g, verbose=g==3)
        for R, p in ((1, 1), (1, 2), (1, 3), (2, 5), (5, 9)):
            count += test(roots, 6, r, [a,b], R, [p] if R > 1 else [],
                          [min(a, Q(p*r, R))]*r)
        count += test(roots, 6, r, [a,b], 2, [3], [a]*g+[b]*g)
    print("delayed sixfold germs", count)


if __name__ == "__main__":
    cases()
