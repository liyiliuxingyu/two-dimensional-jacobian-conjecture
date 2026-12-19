"""G181. Conditional boundary and arithmetic checks. The ruling is proved in the text."""
from itertools import combinations_with_replacement
from pathlib import Path
import sys

from sympy import Matrix, Poly, QQ, Rational, diag, expand, symbols


def verify():
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "seven-20261215"))
    from fifth10 import details, prev

    row = sorted(prev.coarse(5))[52]
    assert row[:4] == (4, 3, 6, 12)
    z, = [z for z, s, g, k in details(5, row) if len(z) == 2 and k == 0]
    assert all((a, b, x[:3]) == ((3, 3), (2, 4), (1, 1, 3)) for a, b, x in z)
    for n in (1, 2):
        A = diag(-2, -1, *([-2] * (n - 1)), -1, -2)
        for i in range(n + 2):
            A[i, i + 1] = A[i + 1, i] = 1
        D = Matrix([Rational(1, 2)] + [1] * (n + 1) + [Rational(1, 2)])
        F = Matrix([0] + [1] * (n + 1) + [0])
        K = -A.diagonal().T - 2 * Matrix.ones(n + 3, 1)
        assert A * F == Matrix([1] + [0] * (n + 1) + [1])
        assert K == -2 * A * D
        assert D.dot(A * D) == 1 and D.dot(K) == -2
        assert 10 - 6 == K.dot(A.inv() * K) == 4
        assert 6 - (n + 3) == 3 - n
    choices = [(e, l) for e in range(2, 5) for l in (2, 4, 6)]
    cases = {z for u in (1, 2) for z in combinations_with_replacement(choices, u)
             if sum((e - 1) * l for e, l in z) == 6}
    assert cases == {((4, 2),), ((2, 6),), ((2, 2), (3, 2)), ((2, 2), (2, 4))}
    d, delta = symbols("d delta")
    assert expand(3 * ((7 - d) + 4 * (14 - d) / 3 + 4*d - 36)) == 5*d - 31
    assert expand((14 - d)/2 + (30 + 2*delta - d)/2 + 2*d - 36) == delta + d - 14
    assert 1 + (36 - 12)//2 == 13
    assert 13 - 3 + 1 == 2 * (14 - 8 - 1) + 1 == 11
    print("G181 boundary equality K^2=4, conditional allocs", sorted(cases))

    s, r, k, b, c, d, e, f, g = symbols("s r k B C D E F G")
    t = r**2 + s
    q = k*r**3 + Rational(3, 2)*k*s*r + b*r/(2*k) + c/(2*k)
    p = k**2*t**3 + b*t**2 + c*r*t + d*t + e*r**2 + f*r + g - q**2
    terms = Poly(expand(p), s, r, domain=QQ.frac_field(k, b, c, d, e, f, g)).terms()
    highest = [(i, j, a) for (i, j), a in terms if i + 3*j >= 8]
    assert highest == [(2, 2, 3*k**2/4)]
    print("G181 degree >=8 terms of the residual", highest)


if __name__ == "__main__":
    verify()
