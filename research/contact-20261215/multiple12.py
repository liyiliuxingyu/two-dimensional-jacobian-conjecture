"""Integer intersection lattices in G163a-c."""
from math import isqrt
import sympy as s


def verify():
    M = -2 * s.eye(7)
    for i, j in [(0, 1), (1, 2), (0, 3), (3, 4), (0, 5), (5, 6)]:
        M[i, j] = M[j, i] = 1
    assert M * s.Matrix([3, 2, 1, 2, 1, 2, 1]) == s.zeros(7, 1)
    for k, h, norm, det, projection in [(1, 2, -14, 6, 0), (2, 4, -26, 2, -16)]:
        exc = [i for i in range(7) if i not in (2, h)]
        assert (-M.extract(exc, exc)).inv()[0, 0] == s.Rational(6, k)
        T = M.copy()
        T[2, 2] += 1
        T[h, h] += 1
        v = s.zeros(7, 1)
        v[2] += 2
        v[h] -= 2
        assert T.det() == det
        assert (v.T * T.inv() * v)[0] == projection
        assert norm + 16 - projection > 0
        volume_squared = -det * norm
        assert isqrt(volume_squared) ** 2 < volume_squared
        print("G163c", k, det, projection, norm + 16 - projection, volume_squared)


if __name__ == "__main__":
    verify()
