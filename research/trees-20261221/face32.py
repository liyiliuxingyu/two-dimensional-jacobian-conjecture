"""Exact checks on the negative-weight face (G690–693)."""
import sympy as sp
from itertools import product

W, x, S, y, H, u, V = sp.symbols("W x S y H u V")
for r in range(1, 25):
    # x^2-Sx+W=0, (x^n-(S-x)^n)^2 as discriminant of the power transform.
    pol = sp.Poly(x*x-S*x+W, x)
    n = 2*r
    power = sp.rem(sp.Poly(x**n, x), pol).as_expr()
    slope = power.coeff(x, 1)
    ref = sum((-1)**i*sp.binomial(n-1-i, i)*W**i*S**(n-1-2*i)
              for i in range(r))
    assert sp.expand(slope-ref) == 0
    square = sp.Poly((S*S-4*W)*slope**2, W)
    assert square.degree() == n-1 and square.LC() == -4*r**2*S**2
print("power transformation identities:", 24)
cases = 0
for m in range(1, 9):
    for a, r in product(range((m-1)//2 + 1), range(1, 6)):
        delta, b = m-2*a, m*r
        # H = g(u)y + G(u)y^2. The coefficients include lower u powers.
        g = 2*u**a + (1 if a else 0)
        G = 3*u**m + u - 1 if m>1 else 3*u-1
        rel = sp.resultant(G*y*y+g*y-H, V*y**(2*r)-1, y)
        disc = sp.Poly(sp.discriminant(rel, V), u, H)
        assert max(i-delta*k for (i,k), cf in disc.terms()) == 2*b-2*r*delta
        assert disc.coeff_monomial(u**(2*b-delta)*H**(2*r-1)) != 0
        lead = sp.Poly(rel, V).LC()
        assert lead == H**(2*r)
        cases += 1
print("discriminants obtained by elimination:", cases)
est = 0
higher = 0
for m in range(1, 18):
    for a, r, q in product(range((m-1)//2+1), range(1, 6), range(3, 10)):
        delta, b = m-2*a, m*r
        for j in range(2*b-delta, 2*b+1):
            k = max(0, -((2*b-2*r*delta-j)//delta))
            assert k >= 2*r-1
            # The contact lower bound at A/B = 1/m, multiplied by 2m.
            assert j+(k-4*r)*m >= -2*m
            assert 2*(1-q*(m+1)) < -2*(m+1)
            est += 1
            higher += int(j > 2*b-delta)
print("integer weight bounds:", est, "including larger u degrees:", higher)
print("All negative-weight face checks passed.")
