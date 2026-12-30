"""Local identities at the conjugate valuation. No existence test for Keller maps."""
from math import gcd
import sympy as sp


def orders():
    single = split = 0
    for s in range(1, 65):
        for ell in range(1, 65):
            for m in range(1, s+1):
                D, rem = divmod(s*(ell+1)+(s+1)*m, ell)
                if rem:
                    continue
                assert D > s and gcd(ell, s+1) == gcd(ell, m+1) == 1
                single += 1
                if ell == 1:
                    continue
                v, u = divmod(m, ell)
                if not v:
                    continue
                d, rem = divmod(s*(ell-1)-(s+1)*u, ell)
                assert not rem
                if d < 0:
                    continue
                assert u < ell-1 and d < s
                assert D+d == 2*s+(s+1)*v >= 3*s+1
                assert m+ell+ell-1-u == ell*(v+2)-1
                split += 1
    return single, split


def local(s, ell, r, a, m):
    # beta=0, numerator 1. Choose constants from the differential identities.
    x, t = sp.symbols('x t')
    D, rem = divmod(s*(ell+1)+(s+1)*m, ell)
    assert not rem and not r % ell and (D-s)*r >= s*(s+2)
    T = 1/(x**ell-a)
    if a:
        v, u = divmod(m, ell)
        d = (s+1)*v-D+2*s
        assert d >= 0 and v > 0
        P = x**u*(x**ell-a)**v
        H = t**D*(t+1/a)**d
    else:
        P = x**m
        H = t**D
    A = sp.cancel(r*P/sp.diff(T, x))
    unit = sp.cancel(1/(P*A**s*H.subs(t, T)))
    assert unit.is_Rational and unit
    H *= unit
    assert not sp.cancel(sp.diff(T, x)**s-r**s*P**(s+1)*H.subs(t, T))
    assert not sp.cancel(1/(P*A**s)-H.subs(t, T))
    assert not sp.cancel(H.subs(t, T)*A**(s+1)*sp.diff(T, x)-r)
    assert sp.denom(sp.cancel(P**ell*T)) == 1
    print("s ell r a m", s, ell, r, a, m, "D", D,
          "A", str(sp.factor(A)), "H0", str(sp.factor(H)))


if __name__ == "__main__":
    print("s,ell=1..64 order profiles for a=0 and a!=0", orders())
    local(1, 1, 1, 0, 1)
    local(2, 2, 2, 0, 2)
    local(4, 3, 9, 0, 1)
    local(2, 2, 2, sp.Integer(1), 2)
    local(4, 2, 4, sp.Integer(-2), 2)
