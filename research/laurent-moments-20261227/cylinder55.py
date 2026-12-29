"""Exact polynomial checks of G2744 and G2757-G2761 over the rationals."""
from collections import Counter
from itertools import combinations
from math import factorial, gcd
from sympy import Poly, QQ, Rational, symbols

z = symbols("z")
Z = Poly(z, z, domain=QQ)
zero = Z*0
gamma = Rational(-11, 7)


def test(roots, p, q, a):
    R = zero+2
    for root, l in roots:
        R *= (Z-root)**l
    n = R.degree()*p
    A, d = q*a, p*a
    F, B = R**q, R**p
    U = {-A: F, 0: Z}
    V = {}
    derivative = B
    c = -gamma/d
    axis = {v: zero for v, _ in roots}
    power = 1+zero
    for j in range(n+1):
        if j:
            derivative = derivative.diff()
            c *= Rational(-q, p-j*q)
            power *= F
        # Integrating the fixed-S expression and expanding at S=z+t^q.
        alt = gamma/a*sum(Rational((-1)**i, factorial(i)*factorial(j-i)*(q*i-p))
                          for i in range(j+1))
        assert c == alt
        V[d-j*A] = (power*derivative*c).exquo(B)
        for root, l in roots:
            v = derivative.eval(root)
            if j < l*p:
                assert v == 0
            if j in (l*p, n):
                assert v != 0
            if v:
                assert j*q > p
                axis[root] += (Z-root)**j*(v*c)
    # Full bracket computed independently on X-coefficients.
    out = {}
    for i, f in U.items():
        for j, g in V.items():
            out[i+j] = out.get(i+j, zero) + i*f*g.diff() - j*f.diff()*g
    assert {k: v for k, v in out.items() if v} == {d: zero+gamma}
    # Critical values raised to q are polynomials with distinct axes.
    critical = []
    defects = 0
    for root, l in roots:
        W = (axis[root]**q).exquo((Z-root)**p)
        assert W.degree() == n*q-p
        power = q*l*p-p
        assert W.exquo((Z-root)**power).eval(root) != 0
        assert power % q
        critical.append(W)
        h = gcd(a, l)
        assert gcd(a//h, l//h) == 1
        defects += q*h*((1+p*l)*(a//h)-1)
    assert all(f != g for f, g in combinations(critical, 2))
    # RH for X^a=R(S-t^q)/t compared with the complete map to V.
    at_infty = gcd(a, q*R.degree()-1)
    twice = -2*a+(a-1)+(a-at_infty)+sum(q*(a-gcd(a,l)) for _, l in roots)
    assert twice == -2*a*n*q + defects + a*n*q - (1+at_infty)
    assert twice >= -2 and twice % 2 == 0
    return 1+twice//2


if __name__ == "__main__":
    count = Counter()
    maxg = 0
    cases = ((1,), (2,), (3,), (4,), (1,1), (1,2), (2,2), (3,1), (3,2), (1,2,1), (1,2,3))
    for j, exps in enumerate(cases):
        roots = list(zip((-2,1,3), exps))
        for p, q in ((1,2),(1,3),(1,4),(2,3),(3,2),(3,4),(4,3)):
            for a in (1, 2+(j % 6)):
                genus = test(roots, p, q, a)
                count[len(roots), genus > 0] += 1
                maxg = max(genus, maxg)
    print("Examples", sum(count.values()), "max genus", maxg)
    for key in sorted(count):
        print("roots, positive genus, number", key, count[key])
