"""Exact C17 and C18 models. No numerical root selection or finite-jet Jacobian test."""
import sys
from pathlib import Path
from math import gcd
import sympy as sp

if not __debug__:
    raise RuntimeError("Assertions are required")

y, z, T = sp.symbols("y z T")
Q = sp.Rational
L = sp.sqrt(-3)
K = sp.QQ.algebraic_field(L)


def poly(p):
    return sp.Poly(p, y, domain=K)


def power(f, exponent, order=7):
    """Coefficients [u^i] of (1+sum f_j(y)u^j)^exponent by differentiation."""
    out = [poly(1)]
    for i in range(1, order+1):
        out.append(sum((out[i-j]*f[j]*(((exponent+1)*j-i)/i)
                        for j in range(1, min(i+1, len(f)))), poly(0)))
    return out


def verify(M, a, f, H):
    # f is y^M times the series in u=z/y^a. H is indexed by effective
    # boundary exponents. Directly verify the complete two-variable identity.
    F = sum(v.as_expr()*z**j*y**(M-a*j) for j, v in enumerate(f))
    q = [poly(0) for _ in range(8)]
    for b, h in H.items():
        for i, v in enumerate(power(f, Q(b, M))):
            q[i] += v*poly(h*y**b)
    g = 0
    for i, v in enumerate(q):
        if i < 7:
            coeff, rem = v.div(poly(y**(a*i)))
            assert rem.is_zero
            g += coeff.as_expr()*z**i
        else:
            assert min(j for (j,) in v.monoms()) == a*i+1-M
    F, g = [sp.Poly(expr, z, y, domain=K) for expr in (F, g)]
    assert F.as_expr().subs(z, 0) == y**M
    assert sp.expand(g.as_expr().subs(z, 0)-sum(h*y**b for b, h in H.items())) == 0
    jac = F.diff(z)*g.diff(y)-F.diff(y)*g.diff(z)
    assert min(i for i, j in jac.monoms()) == 6
    assert jac.nth(6, 0) == 7*M*q[7].nth(7*a+1-M) != 0
    print("M =", M, "g terms =", len(g.terms()), "V(0) =", jac.nth(6, 0))


def strict():
    # (8;12,14,15), a=3. Set l=sqrt(-3), w=l-d, w(0)=1.
    h = -Q(3, 8)/sp.binomial(Q(7, 2), 6)
    H = {12: 1, 14: h, 15: 1}

    def coefficients(w):
        return [poly(1), poly(2), poly(1+y*(L-w)), poly(y*L)]

    w = sp.Integer(1)
    for j in range(1, 4):
        f = coefficients(w)
        residual = sum(hh*power(f, Q(b, 8), 6)[6].nth(14+j-b)
                       for b, hh in H.items())
        w = sp.expand(w-Q(4, 3)*residual*y**j)  # derivative (3/4)*w(0)
    print("H14 =", h, "l =", L, "l-d =", w)
    verify(8, 3, coefficients(w), H)


def critical():
    # (6;9,11) at the degenerate rational ratio 3/2. The square
    # (1+u/2)^2 would solve the vanishing equations but also kill q7.
    A, C = Q(5, 8), Q(3, 32)
    f0 = [poly(1), poly(1), poly(A), poly(C)]
    p = power(f0, Q(3, 2))
    assert p[5].is_zero and p[6].is_zero and not p[7].is_zero
    # Vary coefficients of u^2,u^3. At this P the earlies needed
    # y-corrections start in degree 2. For q6 below order 12 only
    # the boundary terms of orders 9 and 11 are relevant.
    R = power(f0, Q(1, 2))
    d6 = Q(3, 2)*R[3].nth(0)
    assert d6 != 0
    corr = -power(f0, Q(11, 6))[6].nth(0)/d6
    print("Critical cubic correction c =", corr)
    verify(6, 2, [poly(1), poly(1), poly(A), poly(C+corr*y**2)], {9: 1, 11: 1})


def grid():
    # Only necessary filters are being compared, not full realizability.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"slices-20261214"))
    from sieve import invariant_paths
    total = accepted = false_positives = 0
    for r in range(2, 17):
        for b in range(r+1, 6*r+2):
            g = gcd(r, b)
            if g == r:
                continue
            sequences = [(b,)] if g == 1 else [
                (b, c) for c in range(b+1, 6*r+2*g+2) if gcd(g, c) == 1]
            for chars in sequences:
                candidates = {m for m, path in invariant_paths(r, 7, chars)}
                for m in range(1, 9):
                    M, B = r*m, b*m
                    S = M+B-1
                    p = M//2
                    ok = ((7*M) % S == 0 or (7*B) % S == 0 or
                          (M == 2*p and B == 3*p and p >= 4 and p != 6 and
                           len(chars) > 1 and m*chars[1] == 5*p-6))
                    total += 1
                    if ok:
                        accepted += 1
                        assert m in candidates, (r, chars, m)
                    elif m in candidates:
                        false_positives += 1
    print("Grid inputs:", total, "C17 positive:", accepted,
          "extra sieve survivors:", false_positives)


if __name__ == "__main__":
    strict()
    critical()
    grid()
