"""Exact elimination for the two normalized leading polynomials in G2330."""
from fractions import Fraction
from math import gcd, isqrt
import sympy as s

x, u, X, Y, z, T = s.symbols("x u X Y z T")
q = (2*u**2-3)/3
t = 3*(u**2-2)/(2*u**2-3)
v = u*(u+1)/(2*(2*u**2-3))
B = 1+x+v*x**2
A = 1+t*x+t*(v+(t-1)/2)*x**2+t*(t-1)*(v+(t-2)/6)*x**3


def equation():
    a = s.together(A-X).as_numer_denom()[0]
    b = s.together(B-Y).as_numer_denom()[0]
    res = s.resultant(a, b, x)
    factor = 4*u*(2*u**2-3)**3
    F = s.Poly(s.cancel(res/factor), X, Y, domain=s.ZZ[u])
    assert s.expand(res-factor*F.as_expr()) == 0
    assert F.degree(X) == 2 and F.degree(Y) == 3
    assert s.factor(F.coeff_monomial(1)) == u**2*(u+1)*(2*u+3)*(u**2-3)**2
    return F


def pairs():
    assert s.cancel(v**2+(t-2)*v+(t-2)*(t-3)/12) == 0
    L = s.rem(A, B-z, x)
    b = -(u**2-6*u-9)/(u*(u+1)*(2*u+3))
    a = 2*(u**3-u**2+3*u+9)/(u**2*(u+1)**3)
    assert s.cancel(L.subs(z, b)-a) == 0
    assert s.cancel(1-4*v*(1-b)+3/(2*u+3)) == 0
    assert s.cancel(b*b.subs(u, -u) -
                    (-u**4+54*u**2-81)/(u**2*(u**2-1)*(4*u**2-9))) == 0
    norms = []
    for r in range(1, 8):
        y = 3*(r+1)
        if isqrt(y)**2 == y:
            assert r == 2 and b.subs(u, -3) == 1 and b.subs(u, 3) == s.Rational(1, 6)
        else:
            w = Fraction(-y*y+54*y-81, y*(y-1)*(4*y-9))
            assert not s.integer_nthroot(w.denominator, 2*r+1)[1]
            norms.append(str(w))
    print("G2331-G2332 rational denominator checks:", ", ".join(norms))


def bounds(F):
    G = sum(k*X**(2-i)*Y**(3-j) for (i, j), k in F.terms())
    # Work over QQ(u) at the origin, where both A and B are units.
    base = s.QQ.frac_field(u)
    A0, B0 = (s.Poly(a, x, domain=base) for a in (A, B))
    H = sum(A0**(2-i)*B0**(3-j)*k for (i, j), k in F.terms())
    assert H.degree() == 12 and min(i for (i,), _ in H.terms()) == 6
    R = s.resultant(F.as_expr(), G, X)
    factor = u**3*(u+1)*(2*u+3)**4*(u**2-3)**4*(u**2-2)**4
    W = s.Poly(s.cancel(R/(factor*(Y-1)**6)), Y, domain=s.ZZ[u])
    assert W.degree() == 6 and W.all_coeffs() == W.all_coeffs()[::-1]
    lead = 4*u**3*(u+1)*(2*u+3)**2*(u**2-3)**4
    assert s.expand(W.LC()-lead) == 0
    L = [s.Poly(a, u) for a in W.all_coeffs()]
    info = [(a.degree(), sum(abs(j) for j in a.all_coeffs())) for a in L]
    assert info[0] == (14,30656) and max(b for a,b in info) < 3000000
    assert max(a for a,b in info) == 16
    print("G2333 reciprocal pullback: degree 12, order 6 at zero")
    print("G2334 degrees and coefficient 1-norms of reciprocal sextic:", info)


def torsion(F):
    # The product is usable even if u is rational.
    E = {}
    for (i,j), a in F.terms():
        for (k,l), b in F.terms():
            ij = (i+k, j+l)
            E[ij] = E.get(ij, 0) + a*b.subs(u, -u)
    for ij, f in E.items():
        coeff = s.Poly(f, u).terms()
        assert all(k%2 == 0 for (k,), c in coeff)
        E[ij] = s.Poly.from_dict({(k//2,):c for (k,),c in coeff}, T, domain=s.ZZ)
    cases = []
    for m in range(2, 289):
        if sum(gcd(m,i)==1 for i in range(m)) > 12:
            continue
        C = s.Poly(s.cyclotomic_poly(m,z), z)
        pows = [s.Poly(z**e,z).rem(C) for e in range(m)]
        for r in range(m):
            V = [s.Poly(0,T,domain=s.ZZ)]*C.degree()
            for (i,j),f in E.items():
                for (k,),c in pows[(-(3*r+1)*i-(2*r+1)*j)%m].terms():
                    V[k] += f*c
            g = V[0]
            for h in V[1:]:
                g = g.gcd(h)
            assert not g.is_zero
            for a0 in s.ground_roots(g):
                assert not (a0.is_Integer and a0>=6 and a0%3==0 and (a0//3-1)%m==r)
        cases.append(m)
    print("G2335 possible orders above one:", *cases)
    print("G2335 tested residues:", sum(cases), "surviving cases: 0")


if __name__ == "__main__":
    pairs()
    f = equation()
    bounds(f)
    torsion(f)
