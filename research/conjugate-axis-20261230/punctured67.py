"""Cubic contact and the fixed-level exponent test, both over exact rings."""
from fractions import Fraction as Q
from itertools import product
from sympy import Integer, Matrix, cancel, symbols


def cubic():
    tested = 0
    poss = set()
    for r in range(6, 151):
        for G in range(4, r-1):
            d = r-G-1
            for h in (2, 3):
                for l in range(1-h, h):
                    t = Q(l, h)
                    if t.denominator != h or (r*t).denominator > 1:
                        continue
                    j = int(t*r)
                    if j <= -d:
                        continue
                    tested += 1
                    if j > 0:
                        if 2*j < d:
                            poss.add((t, 0))
                    elif h == 2:
                        for k in range(1, 9):
                            if k*r+j < d:
                                poss.add((t, k))
    assert poss == {(Q(1, 3), 0), (Q(-1, 2), 1)}
    print("6<=r<=150; 4<=G<=r-2; -1<t<1; k<=8:", tested, sorted(poss))


def fixed_levels():
    # (k-1)B-2 <= 2+B gives (k-2)B <= 4. This exhausts the bounded test.
    ok = set()
    for k, B, eps, fixed in product(range(3, 7), range(1, 5), (-1, 1), (0, 1)):
        dp, dn = int(eps == 1), int(eps*(-1)**B == 1)
        e = (k-1)*B-2
        if fixed and dn:
            continue
        for j in range(1, k+1):
            if e == dp+(1-j*B)*dn+fixed*B:
                for m in range(1, e//B+1):
                    ok.add((k, B, e, eps, fixed, m))
    assert ok == {(3, 2, 2, -1, 1, 1), (3, 3, 4, 1, 1, 1), (4, 1, 1, 1, 0, 1),
                  (5, 1, 2, 1, 1, 1), (5, 1, 2, 1, 1, 2)}
    print("k, B, e, eps, fixed b=0, m:", sorted(ok))
    b, f = symbols("b f", nonzero=True)
    for k, B, e, eps, _, _ in sorted(ok):
        bp = eps*b/f**B
        fp = 1/f
        det = Matrix([bp, fp]).jacobian([b, f]).det()
        assert cancel(det*(b/bp)**k+Integer(eps)**(1-k)*f**e) == 0
        assert cancel(eps*bp/fp**B-b) == 0
        for j in range(1, k+1):
            assert cancel((fp+1)*b**j/((f+1)*bp**j)-Integer(eps)**(-j)*f**(B*j-1)) == 0
    print("unit action, volume and H1 transformation: checked on this list")


if __name__ == "__main__":
    cubic()
    fixed_levels()
