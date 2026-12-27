"""G124a. Direct mod-two kernel enumeration for the three bridge lengths."""
from itertools import product
from fractions import Fraction


def determinant(matrix):
    a = [list(map(Fraction, row)) for row in matrix]
    d = 1
    for i, row in enumerate(a):
        if not row[i]:
            k = next(j for j in range(i+1, len(a)) if a[j][i])
            a[k], a[i] = row, a[k]
            d = -d
            row = a[i]
        d *= row[i]
        for j in range(i+1, len(a)):
            a[j] = [v-u*a[j][i]/row[i] for u, v in zip(row, a[j])]
    return d


def verify():
    for n in (1, 2, 3):
        s = 7+n
        # First six leaves, then the path including both main curves.
        edges = [(i, 6 if i < 3 else s-1) for i in range(6)]
        edges.extend((i, i+1) for i in range(6, s-1))
        a = [[-2*int(i == j) for i in range(s)] for j in range(s)]
        for i, j in edges:
            a[i][j] = a[j][i] = 1
        det = abs(determinant(a))
        assert det == 16*(4-n)
        kernel = [x for x in product(range(2), repeat=s)
                  if all(sum(u*v for u, v in zip(x, row)) % 2 == 0 for row in a)]
        assert len(kernel) == (32 if n == 2 else 16)
        valid = []
        for x in kernel[1:]:
            assert not any(x[i] and x[j] for i, j in edges)
            if sum(x) % 4 == 0:
                assert not any(x[6:]) and sum(x[:3]) == sum(x[3:6]) == 2
                valid.append(x)
            if n != 2:
                assert not any(x[6:]) and 2*sum(x) % 4 == 0
        assert len(valid) == 9
        print("G124a", n, "|det|", det, "nullity", len(kernel).bit_length()-1,
              "supports surviving parity (all give two paths)", len(valid))
        print("kernel", " ".join("".join(map(str, x)) for x in kernel))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
