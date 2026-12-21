"""Finite checks for B6-33, with assertions enabled and exact fractions."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, gcd

from tube10 import power, residual


@lru_cache(None)
def binary(w):
    if w == 1:
        return ((),)
    return tuple((left, right) for i in range(1, w)
                 for left in binary(i) for right in binary(w-i))


def rerootings(rooted):
    # Add back the marked leaf. The order of each adjacency list is cyclic.
    graph = [[]]

    def attach(node, parent):
        here = len(graph)
        graph[parent].append(here)
        graph.append([parent])
        for child in node:
            attach(child, here)

    attach(rooted, 0)

    def encode(i, previous):
        row = graph[i]
        j = row.index(previous)
        return tuple(encode(child, i) for child in row[j+1:] + row[:j])

    return [encode(row[0], leaf) for leaf, row in enumerate(graph) if len(row) == 1]


def unrooted(w):
    # Identify all rerootings when each new unmarked class is encountered.
    known = set()
    orders = Counter()
    H = 5*w-1
    for code in binary(w):
        if code in known:
            continue
        roots = Counter(rerootings(code))
        assert sum(roots.values()) == w+1 and code in roots
        assert not known.intersection(roots)
        assert len(set(roots.values())) == 1
        order = roots[code]
        assert H % order == 0
        assert gcd(H, 2) % order == 0 or gcd(H, 3) % order == 0
        assert len(roots)*order == w+1
        known.update(roots)
        orders[order] += 1
    assert len(known) == len(binary(w)) == comb(2*w-2, w-1)//w
    count = sum((H//a)*multiplicity for a, multiplicity in orders.items())
    assert (w+1)*count == H*len(known)
    print(f"w={w}, tree classes={sum(orders.values())}, simultaneous bound={count}")


def phases(w, s):
    u, H = 3*w, 5*w-1
    b = power(list(map(Q, s)), Q(3, 2), u)
    R = [0] + [residual(w, b, h) for h in range(1, 2*u)]
    nu = R[u-1]
    assert nu and not any(R[1:u-1]) and not R[u]
    for e in range(H):
        # lambda = exp(2 pi i e/H). R_h scales by lambda^(2w+h).
        j = next((j for j in range(2, u+1) if b[j] and (e*j) % H), None)
        h = next((h for h in range(1, 2*u) if R[h] and (e*(2*w+h)) % H), None)
        if j is None:
            assert h is None
        else:
            assert h == u+j-1
            # Divide both differences by lambda^j-1.
            assert R[h] == (j-1)*H*nu*b[j]/(u*(H+j))


if __name__ == "__main__":
    for w in range(1, 10):
        unrooted(w)
    phases(1, [1, 0, 2])
    phases(2, [1, 0, 0, 2, 0])
    phases(3, [1, 0, 1, 0, Q(5, 8), 0, Q(3, 32)])
    phases(5, [1, 0, 0, 1, 0, 0, Q(5, 12), 0, 0, Q(1, 18), 0])
    print("All phase differences checked for four sample pairs, w=1,2,3,5.")
