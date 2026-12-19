"""G95-G97a: exact arithmetic only, including the filled boundary presentations."""
from math import prod

from sympy import Matrix, Rational, diag, eye, ones, zeros
from sympy.matrices.normalforms import smith_normal_form


def invariants(M):
    assert M.rows == M.cols and M.det() != 0
    entries = tuple(abs(int(x)) for x in smith_normal_form(M).diagonal() if abs(x) > 1)
    assert prod(entries) == abs(M.det())
    return entries


def filling(double, fill_x, twist):
    # Columns are lifted section circles, then h, U, v and the inner meridians.
    p, q = 1 + 4 * twist, -1 - 5 * twist
    assert 5 * p + 4 * q == 1
    A, B = ((4, 4, 4), (5, 5, 1, 1)) if double else ((4, 2), (5, 1))
    axes = [(4 // d, p) for d in A] + [(5 // d, q) for d in B]
    weights = (1, 2, 2) if double else (2, 2)
    c, r = len(axes), len(weights)
    H, U, V, start = c, c + 1, c + 2, c + 3
    M = zeros(start + r)
    for i, (degree, exponent) in enumerate(axes):
        M[i, i] = degree
        M[i, H] = exponent
        M[H, i] = 1
    M[H, U] = 1
    M[U, U] = -1
    M[V, V], M[V, H], M[V, U] = 1, -1, 2 if double else 4
    for i, coefficient in enumerate(weights, start):
        M[U, i] = 1
        if fill_x:
            M[i, V], M[i, i] = 1, coefficient
        else:
            M[i, i] = 1
    return M


def verify():
    assert not (Rational(10, 3) * ones(2) - 4 * eye(2)).is_positive_definite
    candidates = []
    for delta in range(-20, 0):
        S = Rational(10 + delta, 3) * ones(2) - (4 + Rational(delta, 2)) * eye(2)
        assert bool(S.is_positive_definite) == (-16 < delta < -8)
        if S.is_positive_definite and not delta % 2 and not delta % 3:
            candidates.append(delta)
    assert candidates == [-12]
    print("G95 slopes after closure and positivity:", candidates)
    for double in (False, True):
        expected = ((15,), (20,)) if double else ((3,), (2, 2))
        for twist in range(-3, 4):
            Z = filling(double, False, twist)
            X = filling(double, True, twist)
            assert (invariants(Z), invariants(X)) == expected
            r = 3 if double else 2
            cut = X.rows - r
            S = X[cut:, cut:] - X[cut:, :cut] * X[:cut, :cut].inv() * X[:cut, cut:]
            if double:
                assert S == diag(1, 2, 2) - ones(3) / 3
                assert (-S).inv()[1, 1] == Rational(-3, 4)
            else:
                assert S == Matrix([[4, -2], [-2, 4]]) / 3
                assert (-S).inv() == Matrix([[-2, -1], [-1, -2]]) / 2
            assert abs(X.det()) == abs(Z.det()) * S.det()
        print("G96-G97a double =", double, "Smith factors Z, X:", expected, "T:", -S)
    assert {a * a % 40 for a in range(40) if a * a % 20 == 5} == {25}
    assert all((-(a * a + 15) // 20) % 2 == 0 for a in range(40) if a * a % 20 == 5)
    print("G97a integer squares give even self-intersection. Arithmetic checks passed.")


if __name__ == "__main__":
    verify()
