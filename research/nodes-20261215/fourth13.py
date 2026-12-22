"""G182a-b: the 13 fans and the canonical adjunction table for row 39."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from pathlib import Path
import sys

from sympy import Matrix

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "seven-20261215"))
from fifth10 import details, prev


def check_fan(r):
    n = (r - 3) // 2
    fan = [(0, 1)] + [(j, 1) for j in range(1, n + 2)] + [(r, 2)]
    assert all(y*u - x*v == 1 for (x, y), (u, v) in zip(fan, fan[1:]))
    u, v, w = Q(1, 12) - Q(2, r), Q(1, r), Q(1, 6) - Q(1, 2*r)
    assert u*w - v*v == Q(r - 27, 72*r) < 0
    bridge = []
    for a, b, c in zip(fan, fan[1:], fan[2:]):
        k = (a[1] + c[1]) // b[1]
        assert k >= 2 and all(x + z == k*y for x, y, z in zip(a, b, c))
        bridge.append(-k)
    side = u - Q(1, 3) - Q(3, 4) - fan[1][1] + Q(2, r)
    end = w - Q(2, 3) - Q(fan[-2][0], r)
    assert side == -1 - fan[1][1] and end == -1
    main = [int(side)] + bridge + [int(end)]
    chain = main + [-2, -2]

    def contract(j):
        assert chain[j] == -1
        chain[j-1] += 1
        chain[j+1] += 1
        del chain[j]

    contract(len(chain)-3)
    while len(chain) > 2:
        contract(len(chain)-2)
    assert chain == [-1, n]
    # The plane centers have positive multiplicity. A quartic has U = 2 or 3.
    options = []
    for count in range(2, 7-n):
        for mu in combinations_with_replacement(range(1, 4), count):
            if sum(mu) == 6-n and sum(x*x for x in mu) == 12-n:
                assert sum(x-1 for x in mu) >= 2
                assert 1 <= count - 1 <= 3-n
                options.append((count-1, mu))
    assert bool(options) == (r <= 7)
    print("r,n", r, n, "weights M to N", main, "possible (b,mu)", options)
    return fan, main


def adjunction(r, fan, main):
    # M ... N, A, C1, C2, C3, B, H.  Solve on the full graph.
    k = len(main)
    areas = Matrix(main + [-3, -2, -2, -2, -2, -2])
    L = len(areas)
    form = Matrix.diag(*areas)
    for line in [range(k), [0, k], [0, k+1, k+2, k+3], [k-1, k+4, k+5]]:
        for i, j in zip(line, line[1:]):
            form[i, j] = form[j, i] = 1
    contact = Matrix.zeros(L, 1)
    for i, ((x, y), (u, v)) in enumerate(zip(fan, fan[1:])):
        a, b = 5*u - 2*r*v, 2*r*y - 5*x
        if min(a, b) > 0:
            assert min(a, b) == 1
            assert (a*x + b*u, a*y + b*v) == (2*r, 5)
            contact[i], contact[i+1] = a, b
            break
    else:
        raise AssertionError("outside open cones")
    canonical = -2*Matrix.ones(L, 1) - areas
    pole = form.inv()*(contact - canonical)
    assert pole[0] == 8 and pole[k-1] == 15
    assert pole[k:] == [3, 6, 4, 2, 10, 5]
    kd_plus_b = 10 - L + pole.dot(canonical)
    genus_plus_b = 1 + kd_plus_b + pole.dot(contact)/2
    assert genus_plus_b > 7
    print("r", r, "contact", contact[:k], "poles", pole[:k],
          "L, KD+b, pa+b", L, kd_plus_b, genus_plus_b)
    return L, pole[1:k-1], kd_plus_b, genus_plus_b


def main():
    row = sorted(prev.coarse(5))[38]
    assert row[:4] == (4, 3, 5, 9)
    records = list(details(5, row))
    assert len(records) == 1
    z, s, g0, K = records[0]
    assert (s, g0, K) == (1, 0, 0)
    assert [(a, b, d[:3]) for a, b, d in z] == [
        ((1,), (1,), (1, 1, 1)), ((2, 6), (8,), (2, 1, 2))]
    data = {r: check_fan(r) for r in range(1, 27, 2)}
    assert all(Q(2*r, 5) < 6 for r in (1, 3, 5, 7))
    assert {r: adjunction(r, *data[r]) for r in (1, 3, 7)} == {
        1: (8, [], -2, 18), 3: (9, [7], -4, 15), 7: (11, [7, 6, 6], -7, 9)}
    print("G182a-b row 39: 13 fans; 9 plane exclusions, one integral slope, 3 adjunctions.")


if __name__ == "__main__":
    main()
