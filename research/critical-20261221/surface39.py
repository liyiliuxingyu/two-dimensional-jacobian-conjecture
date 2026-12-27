"""Horizontal norm tests on Laurent Keller pairs, not affine counterexamples."""
from math import gcd
import sympy as s

x, y, z, w = s.symbols("x y z w")
cases = [(3, 1, (1,)), (4, 2, (3,)), (6, 2, (3,)), (6, 4, (4, 1)),
         (8, 2, (3, 2)), (8, 4, (6, 3, 1)), (9, 3, (6, 4, 1)),
         (10, 4, (4, 3)), (12, 6, (9, 4, 1))]


def norm_test(a, b, powers):
    g = gcd(a, b)
    A, B = a//g, b//g
    u = x**A*y**B
    P = u**g
    Q = sum(u**p for p in powers)+x*y/((a-b)*P)
    assert s.cancel(P.diff(x)*Q.diff(y)-P.diff(y)*Q.diff(x)) == 1
    h, N, C = a, 0, 1
    for p in powers:
        j = A*p
        hn = gcd(h, j)
        N += (h-hn)*j
        C *= (h//hn)**hn
        h = hn
    N += h*(1-a)
    assert b*N % a == 0 and h*(a-b) % a == 0
    m, L = b*N//a, h*(a-b)//a
    C = s.Rational(C, (a-b)**h)
    for Y, S in [(1, 2), (2, 3), (3, 1)]:
        # R=w*x and w^a=(Y/S)^b. Multiply by x^(a-1) before the norm.
        ratio = s.Rational(Y, S)**b
        E = s.expand(x**(a-1)*(Q.subs(y, Y)-Q.subs({x:w*x, y:S})))
        E = E.xreplace({w**(1-a): w/ratio})
        assert E.is_polynomial(w, x)
        # The first argument is monic. The multiplication matrix fixes the sign.
        mat = s.zeros(a, a)
        for (e,), coeff in s.Poly(E, w).terms():
            for i in range(a):
                q, r = divmod(i+e, a)
                mat[r, i] += coeff*ratio**q
        H = s.Poly(mat.det(method="domain-ge"), x)
        assert H.degree() == N+a*(a-1)
        assert H.LC() == C*s.Integer(Y)**m*(Y**L-S**L)
    print((a, b), powers, "h,L,N,m,C =", h, L, N, m, C)


for case in cases:
    norm_test(*case)
print("Laurent pairs only. Leading terms matched for all", 3*len(cases), "specializations.")
