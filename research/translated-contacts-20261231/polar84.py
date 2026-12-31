"""Two disjoint level curves and diagnostic examples for the polar count."""
from sympy import Poly, symbols, ZZ, diff, resultant, factor, expand, groebner

x, y, v, c = symbols('x y v c')


def length(f, g):
    # Standard monomial count for a finite algebra.
    H = groebner([f, g], x, y, order='lex', domain='QQ')
    leads = [p.LM(order=H.order).exponents for p in H.polys]
    a = min(i for i, j in leads if j == 0)
    b = min(j for i, j in leads if i == 0)
    return sum(not any(i >= r and j >= s for r, s in leads)
               for i in range(a) for j in range(b))


def family():
    X = Poly(x, x, domain=ZZ)
    A = [X**0*2, X]
    for j in range(2, 82):
        A.append(X*A[-1]-A[-2])
    terms = 0
    for m in range(1, 41):
        n = 2*m+1
        roots = []
        for e in (1, -1):
            h = (A[m+1]-e*A[m]).exquo(X-2*e)
            assert h.degree() == m and h.is_sqf and h.eval(2*e) != 0
            assert A[n]-2*e == (X-2*e)*h**2
            if m <= 5:
                u = v**2+2*e
                w = v*h.eval(u)
                assert expand(A[n].eval(u)-w**2) == 2*e
            roots.append(h)
            terms += m
        assert roots[0].gcd(roots[1]).degree() == 0
        assert A[n].diff() == n*roots[0]*roots[1]
        if m in (1, 2, 4):
            F = A[n].as_expr()-y**2
            assert length(diff(F, x), diff(F, y)) == 2*m
            print('degree', n, 'half factors', *(p.as_expr() for p in roots))
    print('odd degrees 3..81, pairs 40, total simple critical points', terms)


def polar():
    # A repeated polar component at y=0, all local length on one cusp.
    for a, b in [(3, 5), (4, 7), (5, 8), (7, 11)]:
        F = y**a-x**b
        d = length(diff(F, x), diff(F, y))
        fy = length(F, diff(F, y))
        assert d == (a-1)*(b-1) == fy-(a-1)
        print('cusp', a, b, 'polar multiplicity', a-1, 'global', d)
    # Diagnostic with several ends. No one-ended assumption here.
    F = y**3+x*y**2-y
    Q = diff(F, y)
    critical = length(diff(F, x), Q)
    assert critical == 0
    v0 = factor(resultant(F-c, Q, y))
    d0 = length(F, Q)
    d1 = length(F-1, Q)
    assert (d0, d1) == (2, 3)
    assert critical == d0-2 == d1-2-1
    print('several ends, resultant', v0, 'lengths', d0, d1, 'critical', critical)


if __name__ == '__main__':
    family()
    polar()
    print('polar comparisons passed')
