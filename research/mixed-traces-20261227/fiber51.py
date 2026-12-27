"""Exact leading maps of type N=4, tested in their coefficient fields.
These are tests of the homogeneous identities only. No lower terms are assumed.
"""
from sympy import QQ, Poly, Rational, symbols, binomial, solve
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions")

x, c = symbols("x c")


def sample(r):
    p, q = 3*r+1, 2*r+1
    m, D, K, M = 3, 4, 5, 3*q
    t0 = r*D+1
    # B(0)=A(0)=1. A is the degree-three truncation of B^(p/q).
    appr = sum(binomial(Rational(p, q), h)*(x+c*x*x)**h for h in range(5)).expand()
    roots = solve(appr.coeff(x, 4), c)
    assert len(roots) == 2
    root = roots[0]
    F = QQ if root.is_Rational else QQ.algebraic_field(root)

    def poly(f):
        return Poly(f, x, domain=F)

    A = poly(sum(appr.coeff(x, j).subs(c, root)*x**j for j in range(4)))
    B = poly(1+x+root*x*x)
    X = poly(x)
    J = q*A.diff()*B-p*A*B.diff()
    assert J == poly(A.LC()*B.LC()*x**D) and not J.is_zero
    P = (A**q - B**p).exquo(X**K).monic()
    assert P.degree() == M-K and P.nth(0) and P.is_sqf
    one = poly(1)
    # -2p+3q = 1. Work in the whole far algebra, without approximating roots.
    W = (A**2*(B**3).invert(P)).rem(P)

    @lru_cache(None)
    def pw(t, i):
        f = (X, W, W-one)[t]
        if i == -1:
            return f.invert(P)
        if i < -1:
            return (pw(t, i+1)*pw(t, -1)).rem(P)
        if not i:
            return one
        return (pw(t, i-1)*f).rem(P)

    assert (pw(1, p)*A).rem(P) == one and (pw(1, q)*B).rem(P) == one

    def trace(a, b, u=0):
        f = (pw(0, a)*pw(1, b)*pw(2, u)).rem(P)
        # Coefficient version of Lagrange interpolation on all simple points.
        return (f*P.diff()).rem(P).nth(P.degree()-1)

    ordinary = 0
    for j in range(1, min(p, q)):
        assert (trace(0, j)+K).expand() == 0
        for a in range(1, (m*j)//(m*r+1)+1):
            assert trace(a, j) == 0
        if j >= 2:
            assert trace(0, 1, j-1) == 0
        ordinary += 1

    def invsums(f):
        # power sums of reciprocal roots by Newton recursion
        out = [f.degree()]
        for j in range(1, D+1):
            out.append((-j*f.nth(j)-sum(f.nth(k)*out[j-k] for k in range(1, j))).expand())
        return out

    sa, sb = invsums(A), invsums(B)
    assert all(F.from_sympy(q*sa[h]-p*sb[h]) == F.zero for h in range(1, D+1))
    slope = -A.nth(1)/p
    assert slope != 0
    rows = [0, 0]
    for b in range(D+1):
        for v in range(t0-r*b+1):
            if b > m*v+m-2:
                continue
            for u in range(t0-r*b-v+1):
                if b+u < D:
                    continue
                top = int(r*b+u+v == t0)
                expected = M if b == D else q*sa[D-b]
                thick = K*slope**u if b+u == D else 0
                result = trace(b-D, r*b+v-t0, u)
                assert F.from_sympy(result+thick-top*expected) == F.zero, (r,b,v,u)
                rows[top] += 1
    print("r", r, "degree", M, "thick", K, "far", P.degree(),
          "ordinary", ordinary, "below/top", *rows, "field degree", 1 if F == QQ else F.mod.degree())


for r in (1, 2, 3, 4):
    sample(r)
