"""Exact supplemental checks for complete or partial order-four orbits.

Run from the repository root: python -B research/slices-20261214/adjacent.py
An explicit root path is optional. Importing companions_extra also checks the
previous signs, rotated rays, local nonsquare and eighth coefficient.
"""
from math import comb
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(root / "research" / "contact-20261214"))
import companions_extra  # noqa: F401
from companions import (R, bx, even, implicit, interval, odd, odds, sc,
                        shifted_sign)


def imaginary_axis():
    # F(L,H) = P(L,H^2) + H Q(L,H^2).
    # Sylvester determinant with ascending coefficients in H^2.
    F = implicit(odds)
    P, Q = F[::2], F[1::2]
    assert len(P) == 4 and len(Q) == 3
    zero = [bx(0)]
    det = odd.determinant([P+[zero], [zero]+P, Q+[zero,zero],
                           [zero]+Q+[zero], [zero,zero]+Q])
    # The degree bound is proved in the paper using products of height sums.
    assert len(det) >= 11 and all(c.lo <= 0 <= c.hi for c in det[11:])
    assert all(((-1)**i*c).lo > 0 for i, c in enumerate(det[:11]))
    print("Order-four orbit: all 11 coefficients of Res(P,Q)(-L) positive.")


def negative_even_branch():
    # The S(E) certificate used L>=W previously. We now need L>=7/20.
    A, U, W = (interval(v) for v in even.boxes)
    f = [W, A*A+U, 2*A, bx(1)]
    a = bx(R(39,20))
    shifted = odd.translate(f, -a)
    assert (shifted[0]+bx(R(7,20))).lo > 0
    assert all(((-1)**(i+1)*v).lo > 0 for i, v in enumerate(shifted) if i)
    assert (-3*a*a+4*A*a-4*U).hi < 0 and (-6*a+4*A).hi < 0
    shifted_sign(even.e_bounds, -R(39,20), -1, -1)
    shifted_sign(even.separate_terms(even.g.terms(), even.boxes), -R(39,20), -1, 1)
    assert 458*sc//1000 < W.lo and W.hi < 459*sc//1000
    print("S(E) has a unique simple positive height on [7/20,infinity).")


def configurations():
    def product(a, b):
        out = [0]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for k, y in enumerate(b):
                out[i+k] += x*y
        return out

    def orbit(no, size):
        return [1] + [no*comb(size, k) for k in range(1, size+1)]

    counts = product(product([1,1], orbit(7, 2)), orbit(31, 4))
    assert counts == [1,139,2067,5525,6665,4371,1519,217]
    assert comb(139, 2)-counts[2] == 4*comb(7,2)+16*comb(31,2) == 7524
    print("Counts by number of companions (0 to 7):", counts)


if __name__ == "__main__":
    imaginary_axis()
    negative_even_branch()
    configurations()
