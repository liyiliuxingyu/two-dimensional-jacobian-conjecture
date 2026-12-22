"""Exact identities and finite checks for G348, G358 and G361-363."""
import math
import sympy as sp
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def divided():
    a, b, c, d, x, y, s, u, v, z = sp.symbols("a b c d x y s u v z")
    assert sp.expand(d*(a*x+b*y)-b*(c*x+d*y)-(a*d-b*c)*x) == 0
    assert sp.expand(a*(c*x+d*y)-c*(a*x+b*y)-(a*d-b*c)*y) == 0
    for h in range(1, 35):
        poly = sum(s**i*u**(h-1-i) for i in range(h))
        assert sp.expand((u-s)*poly-(u**h-s**h)) == 0
        assert sp.expand(poly.subs(u, s)-h*s**(h-1)) == 0
    # A cusp pullback with strict inequality in (348).
    # F(x,y)=(x^3,y), t->(t^2,t), lift x=s^2, y=t=s^3.
    assert (s**2)**3 == (s**3)**2
    assert sp.degree(3*(s**2)**2, s) > 3-1
    print("G348 divided determinant, 34 sharp monomial tests, strict example")


def defect():
    v, z, h = sp.symbols("v z h")
    def jac(p, q):
        return sp.expand(p.diff(v)*q.diff(z)-p.diff(z)*q.diff(v))
    def power(g):
        terms = sp.Poly(g, z).terms()
        assert len(terms) == 1
        return terms[0][0][0]
    for n, k in product(range(1, 6), range(5)):
        Q = z+v**(k+1)
        P = sum(sp.binomial(n, j)*(-1)**j*h**(n-j)*v**(j*(k+1)+1) /
                (j*(k+1)+1) for j in range(n+1)).subs(h, Q)
        assert jac(P, Q) == z**n
        # The order of P on Q=0 gives the finite map's local multiplicity.
        coeff = sp.Poly(P.subs(z, -v**(k+1)), v).terms()
        assert len(coeff) == 1 and coeff[0][0][0] == n*(k+1)+1
        R = sp.resultant(P.diff(v), Q.diff(v), v)
        assert power(R) == n*k
    # A rank zero germ: in coordinates T,u, take u=z+T^m, Q=T u.
    # (T d/dT-u d/du)P=(u-T^m)^2. Its restriction to Q=0
    # has intersection 2+2m by addition along the two axes.
    for m in range(2, 10):
        w = z+v**m
        P = -w**2/2-2*v**m*w/(m-1)+v**(2*m)/(2*m)
        Q = v*w
        assert jac(P, Q) == z**2
        assert P.diff(v).subs({v: 0, z: 0}) == Q.diff(z).subs({v: 0, z: 0}) == 0
        assert power(sp.resultant(P.diff(v), Q.diff(v), v)) == 2*m-1
    print("G358 tangent resultants, 25 rank one, 8 rank zero")


def corner():
    a, b, j, r, z = sp.symbols("a b j r z")
    assert sp.expand(b*r*a-a*(r*b+j)+a*j) == 0
    for h in range(1, 10):
        t = a*b
        w = a**h+3*t+2*t**2
        assert sp.expand(t.diff(a)*w.diff(b)-t.diff(b)*w.diff(a)+h*a**h) == 0
    # Check the log derivative after one monomial change of units.
    P, Q, i, l = sp.symbols("P Q i l")
    mat = sp.Matrix([[-Q, -P], [i, l]])
    assert mat.det() == P*i-Q*l
    for left in range(1, 15):
        for right in range(1, 15):
            # Integral on the oriented interval between two critical points.
            val = sum(Fraction((-1)**j*math.comb(right, j), left+j+1)
                      for j in range(right+1))
            assert val == Fraction(math.factorial(left)*math.factorial(right),
                                   math.factorial(left+right+1))
    cheb = 16*z**5-20*z**3+5*z
    assert sp.discriminant(cheb.diff(z), z) != 0
    assert sp.rem(cheb**2-1, cheb.diff(z)**2, z) == 0
    assert sp.degree(sp.gcd(cheb-1, cheb.diff(z)), z) == 2
    assert sp.degree(sp.gcd(cheb+1, cheb.diff(z)), z) == 2
    print("G361-362 nine corners, log determinant, 196 beta values, two paired critical values")


def twins():
    count = 0
    for delta, k in product(range(1, 151), range(1, 31)):
        tau = Fraction(delta, 2*k+1)
        eta = k*tau
        if (2*eta).denominator != 1:
            continue
        assert eta.denominator == tau.denominator == 1
        e = int(eta+tau)
        for d in range(1, e+1):
            if e % d == 0 and eta % d == 0:
                assert tau % d == 0 and e >= 2*d
                count += 1
    print("G363 compatible integer triples", count)


if __name__ == "__main__":
    divided()
    defect()
    corner()
    twins()
