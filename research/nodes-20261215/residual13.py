"""Q192. Arithmetic checks only. Not used to remove the row."""
from fractions import Fraction as Q
from pathlib import Path
import sys
from sympy import Matrix, Poly, expand, symbols

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "seven-20261215"))
from fifth10 import details, prev
from dual13 import graph, projection, side


def main():
    row = sorted(prev.coarse(5))[15]
    assert row[:4] == (3, 2, 8, 10)
    z, = [z for z, s, g, k in details(5, row)
          if k == 0 and len(z) == 2 and z[0][2][2] == 2]
    left, right = [side(3, 2, t) for t in z]
    assert left == (3, 2, -1, [[-2]])
    assert right == (7, 6, -1, [[-2], [-2, -2]])
    assert 2 < Q(6, 3)+Q(6, 7) < 3
    G = graph(1, left, right)
    assert projection(G) == Q(28, 13)
    H = Matrix([1, 2, 0, 1, 1, 0])
    assert G*H == Matrix([1, 1, 1, 0, 0, 1])
    assert H.dot(G*H) == 3

    u, T, c, a, b, x, y = symbols("u T c a b x y")
    for rank, centers, init in [
        (2, [4, 4, 2, 3, 3], [4, 5]),
        (3, [6, 2, 2, 3, 1, 1], [3, 4, 5]),
    ]:
        K2 = 4-rank
        assert 3-K2 <= 2 and K2 < Q(28, 13)
        assert 36+K2 > 4*7+2
        d = 14+K2
        assert (d % 2 == 0) == (rank == 2)
        if rank == 2:
            assert 25-d-2 < 2*2*2
        assert len(centers) == 3+rank
        delta = 15+K2
        assert sum(m*(m-1)//2 for m in centers)+delta == 36
        j = 2*delta-9
        cap = 80-2*j
        allowed = {(i, s) for i in range(6) for s in range(6) if 10*i+8*s <= cap}
        assert max(i+s for i, s in allowed) == rank+1
        assert (2, 2) not in allowed
        if rank == 2:
            assert max(2*i+s for i, s in allowed) < 8
        else:
            assert not any((i, 4-i) in allowed for i in range(2, 5))
        for k in init:
            P = {3: T**3*(T-a)*(T-b), 4: T**4*(T-a), 5: T**5}[k]
            pk = P.expand().coeff(T, k)
            test = Poly(expand((P+c*u+x*u**2+y*u*T)**2), u, T)
            assert test.coeff_monomial((1, k)) == 2*c*pk
            if k >= 4:
                assert 2+k < 8 and (1, k) not in allowed
            else:
                assert [(i, s) for i, s in allowed if i == 1 and s >= k] == [(1, 3)]
            assert test.coeff_monomial((2, 2)) == y**2
        print("Q192 b_R, centers, delta, weight cap:", rank, centers, delta, cap)


if __name__ == "__main__":
    main()
