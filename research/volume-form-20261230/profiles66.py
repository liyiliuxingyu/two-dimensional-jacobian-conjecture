"""Enumerate intersection profiles for (3948) and (3950), using integers only."""
from itertools import combinations_with_replacement, product
from math import gcd


def profiles():
    totals = [0] * 5
    for m in range(2, 8):
        for v in range(2, 12):
            for row in combinations_with_replacement(range(v, -1, -1), m):
                w = sum(row)
                if not 0 < w < m*v:
                    continue
                h, t = divmod(w, v)
                D = v * (w-sum(row[:h])) - t*row[h]  # v L*
                costs = [sum(min(a*(v-x), (v-a)*x) for x in row)
                         for a in range(v+1)]
                assert D == max(costs) == costs[row[h]]
                half = sum(min(x, v-x) for x in row)
                assert 2*D >= v*half
                assert (D > 0) == (half > 0)
                d = gcd(w, v)
                j, k = v//d, w//d
                u = k % j
                A = sum(v-x for x in row[:h])
                B = sum(row[h+1:])
                assert j*D == v*(d*u*(j-u)+(j-u)*A+u*B)
                if 2 <= u <= j-2:
                    assert j*D >= v*(v+d*(j-4)) > v*v
                totals[0] += 1
                totals[1] += int(half > 0)
                totals[2] += int(j*D >= v*v)
                totals[3] += int(2 <= u <= j-2)
                totals[4] += int(D == 0)
    return totals


def endpoints():
    # Independent half-integer test. Both endpoints vary, including clamped tails.
    count = sharp = 0
    for v in range(2, 6):
        for row in combinations_with_replacement(range(v, -1, -1), 3):
            w = sum(row)
            if not 0 < w < 3*v:
                continue
            h, t = divmod(w, v)
            D = v * (w-sum(row[:h])) - t*row[h]
            for l, r in ((0, 1), (1, 3), (2, 5)):
                for p in product(range(2*l-1, 2*r+2), repeat=3):
                    def price(j):
                        return sum(max(2*j-z, 0)*x+max(z-2*j, 0)*(v-x)
                                   for x, z in zip(row, p))
                    val = v*max(price(l), price(r))
                    assert val >= 2*(r-l)*D
                    count += 1
                    sharp += int(val == 2*(r-l)*D)
    return count, sharp


if __name__ == "__main__":
    print("M=2..7 v=2..11 profiles, mixed, jL>=v, interior, zero", profiles())
    print("M=3 v=2..5 half-integer endpoint tests, tight", endpoints())
