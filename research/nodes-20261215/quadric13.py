"""G185d. Blowdown matrices, cubic and line centers, independent adjunction."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys

from sympy import Matrix

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "seven-20261215"))
from fifth10 import details, prev


def check(n):
    # T0 A C1 C2 C3 H, followed by bridge and Tn
    form = Matrix.diag(*([-2]*(5+n)+[-1]))
    for path in ([0, 1], [0, 2, 3, 4], [0]+list(range(6, 6+n))+[5]):
        for i, j in zip(path, path[1:]):
            form[i, j] = form[j, i] = 1

    def blowdown(j):
        assert form[j, j] == -1
        reduced = form + form[:, j]*form[j, :]
        reduced.row_del(j)
        reduced.col_del(j)
        return reduced

    while form.rows > 6:
        form = blowdown(form.rows-1)
    assert form[0, 0] == -1 and form[5, 5] == n-2
    required = None
    if n < 5:
        contact = Matrix([5, 0, 0, 0, 0, 3*n])
        k = -2*Matrix.ones(6, 1) - form.diagonal().T
        # Solve K = D - poles; verify the order 8 on T0 independently.
        poles = form.inv()*(contact-k)
        assert list(poles) == [8, 4, 6, 4, 2, 4]
        kd_plus_b = 4 + poles.dot(k)
        genus_plus_b = 1 + kd_plus_b + poles.dot(contact)/2
        local = 2*(3*n-1)
        required = genus_plus_b-local
        assert required == 19-4*n > 4-n

    for j in (0, 1, 1, 1):
        form = blowdown(j)
    assert form == Matrix([[2, 4], [4, n+2]])
    # Blow up A and H at their common point.
    form = form.diag(form, 0) - Matrix([1, 1, -1])*Matrix([[1, 1, -1]])
    assert form == Matrix([[1, 3, 1], [3, n+1, 1], [1, 1, -1]])
    possible = set()
    # The line and cubic use <= 2 + (8-n) centers, counting their union.
    for count in range(3, 11-n):
        for mu in combinations_with_replacement(range(3), count):
            if sum(m*m for m in mu) != 8-n or sum(m*(m-1) for m in mu) != 2:
                continue
            for i, j in combinations(range(count), 2):
                if mu[i] + mu[j] != 2 or not all(m or k in (i, j) for k, m in enumerate(mu)):
                    continue
                assert 1 <= count-2 <= 4-n
                possible.add(count - 2)
    print("n", n, "b_R from centers", sorted(possible), "b_R from simple axis", required)
    assert required not in possible
    return sorted(possible)


def main():
    row = sorted(prev.coarse(5))[36]
    assert row[:4] == (4, 3, 5, 9)
    records = [z for z, s, g, K in details(5, row) if len(z) == 2 and (s, g, K) == (1, 0, 0)]
    assert len(records) == 1
    assert [(a, b, d[:3]) for a, b, d in records[0]] == [
        ((3,), (1, 2), (1, 1, 2)), ((3, 3), (2, 4), (1, 1, 3))]
    assert [check(n) for n in range(1, 6)] == [[2, 3], [1, 2], [1], [], []]
    print("G185d row 37 double component only: all five graph tests OK")


if __name__ == "__main__":
    main()
