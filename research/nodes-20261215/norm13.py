"""G189. Check bridge and fiber data, then the weighted approximate square."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys

from sympy import Matrix, diag, symbols, Poly, expand

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "seven-20261215"))
from fifth10 import details, prev


def fiber(n):
    # Tree order T0, A, B1, B2, L1,...,L_{n-2}
    k = n+2
    G = diag(*([2]*k))
    edges = [(0, 1), (0, 2), (2, 3)]
    if n >= 3:
        edges += [(0, 4)] + [(i-1, i) for i in range(5, k)]
    for i, j in edges:
        G[i, j] = G[j, i] = -1
    M = G.inv()
    r = 0 if n == 2 else k-1
    options = []
    for u in product(*(range(1 + int(1/v)) for v in M.row(r))):
        y = M * Matrix(u)
        if y[r] == 1 and all(v.q == 1 for v in y):
            options.append((u, tuple(y)))
    print("n", n, "inverse row", list(M.row(r)), "fiber solutions", options)
    if n == 2:
        assert options == [((0, 1, 0, 1), (1, 1, 1, 1))]
    if n == 4 or n == 5:
        (u, y), = options
        j = 1 if n == 4 else 3
        assert u[j] == sum(u) == 1 and y[j] == 2
    if n == 6:
        assert not options


def main():
    row = sorted(prev.coarse(5))[15]
    assert row[:4] == (3, 2, 8, 10)
    z, = [z for z, _, _, k in details(5, row) if k == 0 and len(z) == 2
          and [a[2][2] for a in z] == [1, 7]]
    assert z[0][:2] == ((1,), (1,))
    assert z[1][:2] == ((1, 2, 2, 2, 2), (3, 3, 3))
    assert all(a[2][0] == 1 for a in z)
    assert 6 < 6 + Q(6, 9) < 7
    for n in (1, 2, 3):
        assert not any(4 < Q(7*j, 7-i) < Q(7*n, 8)
                       for i in range(1, 7) for j in range(1, n))
        if n != 2:
            b = 10 - 4 - n + 72 - 60 - Q(7*n-7, 2)
            assert b == {1: 17, 3: 8}[n]
    for n in range(2, 7):
        fiber(n)
    for b in (1, 2):
        K2 = 3-b
        J2 = K2 - 24 + 60 - 2
        assert J2 == 34+K2 and J2 > 28
        d = J2 - 21
        assert b == 1 or (21-d) % 2 == 1
        delta = 1 + (J2 + K2 - 12)//2
        assert delta == 12 + K2
        bounds = [(60 - 10*i - 2*(2*delta-5))//6 for i in range(3)]
        assert bounds[0] <= 3 and bounds[1] <= 1 and bounds[2] < 0
        print("b_R,delta,degree ceilings", b, delta, bounds)

    v, eps = symbols("v eps")
    mid = symbols("a:3")
    gap = symbols("d:3")
    F = Poly(1, v)
    for a, d in zip(mid, gap):
        F *= Poly((v-a)**2 - eps*d, v)
    # eps stands for an error of order at least 42.
    x = F.nth(5)/2
    y = expand((F.nth(4)-x*x)/2)
    z = expand((F.nth(3)-2*x*y)/2)
    T = Poly(v**3 + x*v**2 + y*v + z, v)
    diff = F-T**2
    assert diff.degree() <= 2
    assert all(c.subs(eps, 0) == 0 for c in diff.all_coeffs())
    assert all(min(4*d-d, 2*d) > 1 for d in (1, 2))
    assert min(10-4, 5) > 1
    print("G189 all coefficient checks passed")


if __name__ == "__main__":
    main()
