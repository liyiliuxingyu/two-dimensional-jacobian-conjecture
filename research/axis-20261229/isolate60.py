"""Check the group words in G3442–3443 on complete small injection tables."""
from itertools import permutations
from collections import Counter
from math import factorial, perm

if not __debug__:
    raise RuntimeError("Enable assertions")


def mul(g, h):
    return tuple(g[t] for t in h)


def inv(g):
    ans = list(range(len(g)))
    for i, t in enumerate(g):
        ans[t] = i
    return tuple(ans)


def conj(g, h):
    return mul(mul(g, h), inv(g))


def comm(g, h):
    return mul(conj(g, h), inv(h))


def product(n, triples):
    ans = list(range(n))
    for u, v, w in triples:
        assert len({u, v, w}) == 3
        assert ans[u] == u and ans[v] == v and ans[w] == w
        ans[u], ans[v], ans[w] = v, w, u
    return tuple(ans)


def run(t, first, second):
    def pt(i, v):
        return 8*i+v
    n = 8*t
    a, b, c = 5, 6, 7
    y, z = 0, 1
    # b is used again as a spare label, and three spare labels are active.
    d1, d2, d3, d4 = 6, 2, 3, 4
    def diag(idx, u, v, w):
        return product(n, ((pt(i, u), pt(i, v), pt(i, w)) for i in idx))
    active = [pt(i, r) for i in range(t) for r in range(5)]
    Q = diag(second, y, c, z)
    V = diag(second, c, d3, d4)
    hits = Counter()
    for images in permutations(active, len(first)):
        # Only the injection i -> k(x_i) matters. It always extends to a
        # permutation of active letters, fixing the three others in each chart.
        pairs = [(i, v//8) for i, v in zip(first, images)
                 if v % 8 == y and v//8 in second]
        P = product(n, ((v, pt(i, a), pt(i, b)) for i, v in zip(first, images)))
        C = conj(P, Q)
        assert [(i, j) for i in first for j in second
                if C[pt(i, a)] == pt(j, c)] == pairs
        assert all(C[pt(i, r)] == pt(i, r) for i in range(t)
                   for r in (d1, d2, d3, d4))
        U = conj(C, diag(first, a, d1, d2))
        step1 = comm(U, V)
        assert step1 == product(n, ((pt(j, c), pt(i, d1), pt(j, d3)) for i, j in pairs))
        step2 = comm(step1, diag(first, d1, d2, d4))
        assert step2 == product(n, ((pt(i, d1), pt(j, d3), pt(i, d2)) for i, j in pairs))
        step3 = comm(inv(step2), diag(first, d1, a, d4))
        assert step3 == diag([i for i, j in pairs], d1, d2, a)
        hits[len(pairs)] += 1
    assert sum(hits.values()) == perm(5*t, len(first))
    print("charts", t, "I", first, "J", second, "hits", sorted(hits.items()))


for t in range(1, 4):
    run(t, tuple(range(t)), tuple(range(t)))
run(3, (0, 1), (2,))
run(3, (2,), (0, 1))
run(4, (0, 2), (1, 3))
run(4, (0, 2), (0, 2))

# k=1 strictly maximizes the centralizer order among order-three elements.
for n in range(8, 65):
    top = 3*factorial(n-3)
    assert all(top > 3**k * factorial(k)*factorial(n-3*k) for k in range(2, n//3+1))
print("centralizer inequalities n=8..64 verified")
