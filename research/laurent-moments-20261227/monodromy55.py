"""Exact finite-group checks for G2762, G2764, G2768 and G2775-2778."""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd, factorial


def mult(g, h, a):
    s, u = g
    t, v = h
    return (tuple(s[j] for j in t),
            tuple((u[j]+x) % a for j, x in zip(t, v)))


def closure(gens, a):
    n = len(gens[0][0])
    e = (tuple(range(n)), (0,)*n)
    seen = {e}
    stack = [e]
    while stack:
        g = stack.pop()
        for h in gens:
            c = mult(g, h, a)
            if c not in seen:
                seen.add(c)
                stack.append(c)
    return seen


def two_cycles(r, a):
    # l = r, p = 1, q = 2. Poles of orders 1 and 2*r-1.
    n = 2*r
    base = list(range(n))
    gens = []
    for cyc, edges in [(list(range(r+1)), {r: r}),
                       ([1, 0]+list(range(r+1, n)), {1: 1, n-1: r-1})]:
        perm = base[:]
        v = [0]*n
        for i, j in zip(cyc, cyc[1:]+cyc[:1]):
            perm[i] = j
            v[i] = edges.get(i, 0) % a
        gens.append((tuple(perm), tuple(v)))
    return gens


def test_four():
    for a in range(1, 13):
        g, h = two_cycles(2, a)
        group = closure((g, h), a)
        assert len({s for s, _ in group}) == 12
        K = {v for s, v in group if s == tuple(range(4))}
        expected = {v for v in product(range(a), repeat=4)
                    if sum(v) % gcd(6, a) == 0 and
                    all((w-v[0]) % gcd(2, a) == 0 for w in v)}
        assert K == expected
        assert len(group) == len(K)*12
        print("four", a, len(K), len(group))


def parity(s):
    return sum(x > y for i, x in enumerate(s) for y in s[i+1:]) % 2


def test_six():
    for a in (1, 2, 3, 4):
        g, h = two_cycles(3, a)
        full = closure((g, h), a)
        base = {s for s, _ in full}
        assert len(base) == 120
        assert len({s[:3] for s in base}) == 120
        pairs = {(3*k % a, k % 2) for k in range(2*a)}
        assert all((sum(v) % a, parity(s)) in pairs for s, v in full)
        assert len(full) == len(pairs)*60*a**5
        print("six", a, len(full))


def test_support():
    # All unordered pairs of distinct nontrivial permutations on 3..6 letters
    # that satisfy the support inequality or equality.
    for n in range(3, 7):
        e = tuple(range(n))
        supp = {s: {i for i in e if i != s[i]} for s in permutations(e) if s != e}
        count = Counter()
        for s, t in combinations(supp, 2):
            p, q = supp[s], supp[t]
            if len(p)+len(q) > n+2 or len(p | q) < n or not p & q:
                continue
            orbit = {0}
            for _ in range(n):
                orbit |= {j for i in orbit for j in (s[i], t[i])}
            if len(orbit) < n:
                continue
            if len(p)+len(q) < n+2:
                assert len(p & q) == 1
                # A direct check of group order independent of the proof.
                order = len(closure(((s, (0,)*n), (t, (0,)*n)), 1))
                assert order == factorial(n) // (1 if (parity(s) or parity(t)) else 2)
                count["strict"] += 1
                continue
            count["equality"] += 1
            if min(len(p), len(q)) == 2:
                continue
            # Every invariant block system has a block through 0.
            has_two = False
            for k in range(2, n):
                if n % k:
                    continue
                for others in combinations(range(1, n), k-1):
                    first = frozenset((0,)+others)
                    blocks = {first}
                    todo = [first]
                    while todo:
                        Y = todo.pop()
                        for w in s, t:
                            B = frozenset(w[i] for i in Y)
                            if B not in blocks:
                                blocks.add(B)
                                todo.append(B)
                    if len(blocks) * k != n:
                        continue
                    assert k == 2
                    has_two = True
                    swap = {i: j for B in blocks for i, j in permutations(B, 2)}
                    assert all(w[swap[i]] == swap[w[i]] for i in e for w in (s,t))
            if has_two:
                count["pair system"] += 1
        print("supports", n, sorted(count.items()))


if __name__ == "__main__":
    test_four()
    test_six()
    test_support()
