"""Exact checks of a local analytic example and a finite partial-fraction test."""
from fractions import Fraction
from math import comb, factorial, prod

from sympy import Poly, Rational as Q, expand, symbols


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    x, y = symbols("x y")
    f = x*y
    g = y**2/2 + x**3*y - x**6/6 + x*y**2 + Q(2, 3)*x**4*y - x**7/7
    jac = f.diff(x)*g.diff(y) - f.diff(y)*g.diff(x)
    assert expand(jac - (y-x**3)**2*(1+x)) == 0
    assert f.subs(y, x**3) == x**4
    assert expand(g.subs(y, x**3) - Q(4, 3)*x**6 - Q(32, 21)*x**7) == 0
    assert min(i for (i,) in Poly(g.subs(x, 0), y).monoms()) == 2
    assert min(i for (i,) in Poly(g.subs(y, 0), x).monoms()) == 6
    print("Local model verified: orders 2+6, index 3, exponents (4;6,7).")
    count = 0
    for M in range(2, 25):
        for n in range(1, 25):
            if n % M == 0:
                continue
            D = (M-1)*n
            lhs = sum(Fraction((-1)**(n-j)*comb(n, j), M*j-D) for j in range(n+1))
            rhs = Fraction((-1)**n*factorial(n)*M**n,
                           prod(M*j-D for j in range(n+1)))
            assert lhs == rhs and lhs != 0
            count += 1
    print("Partial-fraction sample checks:", count)


if __name__ == "__main__":
    verify()
