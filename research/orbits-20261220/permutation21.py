"""Finite checks of cyclic shifts in G354-355. No search bound is used by the proof."""
import math
from sympy.combinatorics import Permutation, PermutationGroup

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def lifts(M, d, cycles, v):
    perm = list(range(M))
    used = set()
    for cyc in cycles:
        assert not used.intersection(cyc)
        used.update(cyc)
        for a, b in zip(cyc, cyc[1:]+cyc[:1]):
            perm[a] = b
    shifts = [v.get(i, 0) for i in range(M)]
    lift = Permutation([d*perm[i]+(j+shifts[i]) % d
                        for i in range(M) for j in range(d)])
    base = Permutation(perm)
    lengths = []
    for cycle in base.full_cyclic_form:
        t = math.gcd(d, sum(shifts[i] for i in cycle))
        lengths.extend([len(cycle)*d//t]*t)
    assert sorted(lengths) == sorted(map(len, lift.full_cyclic_form))
    return lift, base, (sum(shifts) % d, (1-base.signature())//2)


def check(M, d, data):
    full, base, signs = zip(*(lifts(M, d, c, v) for c, v in data))
    assert all(f.support() and len(f.support()) < d*M for f in full)
    H, G = PermutationGroup(full), PermutationGroup(base)
    assert H.is_transitive()
    assert G.order() in (math.factorial(M), math.factorial(M)//2)
    image = {(0, 0)}
    while True:
        nxt = image.union({((i+a) % d, (j+b) % 2) for i, j in image for a, b in signs})
        if nxt == image:
            break
        image = nxt
    predicted = d**(M-1) * math.factorial(M)//2 * len(image)
    assert H.order() == predicted
    for j in range(1, M):
        assert H.contains(lifts(M, d, [], {0: 1, j: -1})[0])
    return predicted, len(image)


def main():
    for M in (7, 8):
        for d in (2, 3, 4, 6):
            alternating = [([[0, 1, i]], {}) for i in range(2, M)]
            odd = [([[1, 2]], {1: 1})]
            # Generated entirely by lifts with fixed points. Include mixed
            # lengths, composite shifts and a translation of total zero.
            paired = [([[0, 1, 2], [3, 4, 5]], {0: 1, 3: -1})]
            multi = [([[0, 1], [2, 3, 4]], {0: 2, 3: 1})]
            res = [check(M, d, alternating+paired),
                   check(M, d, alternating+paired+odd),
                   check(M, d, alternating+paired+odd+multi),
                   check(M, d, alternating+paired+odd+[([[3, 4]], {})])]
            print("M,d", M, d, "(order,image)", res)
    M, d = 7, 3
    A = [lifts(M, d, [[0, 1, i]], {})[0] for i in range(2, M)]
    shift = lifts(M, d, [], {i: 1 for i in range(M)})[0]
    H = PermutationGroup(A+[shift])
    assert H.is_transitive() and len(shift.support()) == M*d
    assert not H.contains(lifts(M, d, [], {0: 1, 1: -1})[0])
    print("missing fixed-point hypothesis", H.order())


if __name__ == "__main__":
    main()
