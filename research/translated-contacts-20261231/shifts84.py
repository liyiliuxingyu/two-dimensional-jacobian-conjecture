"""Vertical translates. Exact univariate resultants and a family of monomial curves."""
from math import gcd
import sympy as S


def monomial():
    counts = [0]*3
    checked = 0
    for a in range(1, 65):
        for b in range(1, 71):
            if gcd(a, b) != 1:
                continue
            # H=(1-zeta^b)*u^b, zeta != 1, hence b simple roots at each nonzero shift.
            m = min(a, b)
            A = a-m
            de2 = (a-1)*(b-1)
            term = A-1+de2-m*(m-1)
            assert term >= -1
            against = a*a-2*a*A+A*A+term
            assert against == (a-1)*b
            assert de2+a-1 == (a-1)*b
            # Self-comparison. No excess away from the diagonal.
            assert m*(m-1) == a*(a-1)-2*(a-1)*A+A*(A-1)
            counts[(term>0)-(term<0)+1] += 1
            checked += 1
    print('monomial coprime pairs', checked, 'terms negative, zero, positive', counts)


def three_ends():
    u, v, c, t, X = S.symbols('u v c t X')
    f = lambda z: z+1/(z**2-1)
    A = (v**2-1)*((v+c)**2-1)
    T = S.expand(A-2*v-c)
    assert S.cancel((f(v+c)-f(v))*A-c*T) == 0
    assert S.cancel(S.diff(f(v), v)*(v**2-1)**2-T.subs(c, 0)) == 0
    p = S.Poly(S.discriminant(T, v)/16, c)
    assert p.degree() == 8 and p.is_sqf
    assert p.eval(0)*p.eval(2)*p.eval(-2) != 0
    bad = S.factor(S.resultant(T, A, v))
    assert S.expand(bad-(c**2-4)**2) == 0
    for b in [2, -2]:
        assert S.gcd(T.subs(c, b), A.subs(c, b), v).as_poly(v).degree() == 1
        assert T.subs({v:-b//2, c:b}) == 0
    # The critical values of f are also simple and distinct.
    h = S.expand((v-X)*(v**2-1)+1)
    hdisc = S.Poly(S.discriminant(h, v), X)
    assert hdisc.degree() == 4 and hdisc.is_sqf
    assert S.discriminant(T.subs(c, 0), v) == -1456
    # For either finite pole e=+/-1, the inverse starts e+e*t/2 with t=1/x.
    for e in [1, -1]:
        v0 = e+e*t/2
        g = S.expand(((t*v-1)*(v**2-1)+t))
        assert S.expand(g.subs(v, v0)).as_poly(t).nth(0) == 0
        assert S.expand(g.subs(v, v0)).as_poly(t).nth(1) == 0
        assert S.diff(g, v).subs({v:e,t:0}) == -2*e
    # At a simple zero of p, the quartic has exactly one double root.
    # Check independently by the first nonconstant subresultant.
    subs = S.subresultants(T, S.diff(T, v), v)
    linear = [f for f in subs if S.degree(f, v) == 1][0]
    assert S.gcd(S.Poly(linear, v).LC(), p.as_expr(), c) == 1
    print('quartic', S.factor(T))
    print('disc/16', p.as_expr(), 'excluded', bad)
    print('critical values polynomial', hdisc.as_expr())
    print('linear subresultant', linear)
    # 8 losses at finite tangencies, 2 losses at common poles.
    assert 3-2*4+8//2+2//2 == 0
    for bad_inf, bad_fin in [(0, 0), (0, 1), (1, 0)]:
        actual = 4-bad_inf-bad_fin
        mixed = 9-24+4+(8-bad_fin)+(2-bad_inf)+5
        assert actual == mixed
        print('infinity, finite losses', bad_inf, bad_fin, 'weighted pairs', actual)


if __name__ == '__main__':
    monomial()
    three_ends()
    print('exact comparisons passed')
