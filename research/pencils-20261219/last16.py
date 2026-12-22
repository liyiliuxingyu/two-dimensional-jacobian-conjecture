"""G214. Row 34: boundary intersections, centre multiplicities and conductor."""
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions required")


def boundary():
    main = Fraction(8, 12)-2*(Fraction(1, 2)+Fraction(1, 3))
    assert main == -1
    G = [[-1, 1, 1, 1, 1], [1, -2, 0, 0, 0], [1, 0, -2, 0, 0],
         [1, 0, 0, -3, 0], [1, 0, 0, 0, -3]]
    K = [-2-G[j][j] for j in range(5)]
    L = [8, 4, 4, 3, 3]
    GL = [sum(x*y for x, y in zip(row, L)) for row in G]
    assert GL == [6, 0, 0, -1, -1]
    assert [x+y for x, y in zip(K, GL)] == [5, 0, 0, 0, 0]
    KL = sum(x*y for x, y in zip(K, L))
    LL = sum(x*y for x, y in zip(GL, L))
    assert (KL, LL) == (-2, 42)
    for _ in range(2):
        assert G[0][0] == -1
        G = [[row[j]+row[0]*G[0][j] for j in range(1, len(G))]
             for row in G[1:]]
    assert G == [[0, 2, 2], [2, -1, 2], [2, 2, -1]]
    print("G214a: K.L, L^2", KL, LL, "contracted Gram", G)
    return KL, LL


def centres():
    possible = []
    for k in range(2, 8):
        rows = [a for a in product(range(3), repeat=k)
                if -1+sum(x*x for x in a) == 4*(1+sum(x*(x-1)//2 for x in a))]
        assert all(a.count(1) == 5 for a in rows)
        pairs = sum(sum((x-y)**2 for x, y in zip(a, b)) == 6
                    for a in rows for b in rows)
        if pairs:
            possible.append(k)
        print("G214b: k, rows, ordered pairs", k, len(rows), pairs)
    assert possible == [7]


def conductor(KL, LL):
    K2 = 10-(5+6)
    D2, KD = K2+2*KL+LL, K2+KL
    assert (D2, KD) == (37, -3)
    twice_delta = 2+D2+KD
    exponent, remainder = divmod(twice_delta+4, 4)
    assert not remainder and exponent == 10 and exponent % 5 == 0
    print("G214c: D^2, K.D, 2 delta, first exponent", D2, KD, twice_delta, exponent)


if __name__ == "__main__":
    products = boundary()
    centres()
    conductor(*products)
