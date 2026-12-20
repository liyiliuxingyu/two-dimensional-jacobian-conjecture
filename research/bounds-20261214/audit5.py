"""A20--A22. Direct Laurent and Jacobian checks over QQ or QQ[x]/(x^2+3).

No tree construction or precomputed test cases are imported. These identities
do not verify implicit function arguments or the existence of Keller maps.
"""
from fractions import Fraction as F
import sympy as s


if not __debug__:
    raise RuntimeError("Assertions are required")


def check_fourth_volume():
    # Alternative tree going from 2295 directly to 1836.
    outside = F(1216, 153) + F(4 * 8, 153)
    assert outside == 8 + F(24, 153)
    tau = (24 - F(5, 2) * outside) / 9
    assert tau == F(184, 459)
    assert F(3, 5) * 1224 * (24 + tau) == 17920
    print("A20: corrected outside sum", outside, "last order", tau, "degree 17920")


x, y, z, a, t = s.symbols("x y z a t")
R = s.Rational
c = -R(384, 7)


def check_normalized():
    f = y**2 + a
    g = y**3 + R(3, 2)*a*y + R(6, 5)*(y**5 + R(5, 2)*a*y**3 + R(15, 8)*a**2*y)
    moment = s.binomial(R(3, 2), 2)*a**2 + R(6, 5)*s.binomial(R(5, 2), 3)*a**3
    assert s.expand(moment - R(3, 8)*a**2*(1+a)) == 0
    jac_a = f.diff(a)*g.diff(y) - f.diff(y)*g.diff(a)
    assert s.expand(jac_a - 2*moment.diff(a)) == 0
    print("A21: exact Jacobian identity for a^2(1+a)=z^2")


def check_invariant_obstruction():
    A, B = s.symbols("A B")
    co = sum(s.binomial(R(3, 2), j)*(A*t+B*t**2)**j for j in range(7)).expand()
    d2 = (A**2-4*B)**2
    assert s.expand(co.coeff(t, 5) + 3*A*d2/256) == 0
    assert s.expand(co.coeff(t, 6) - d2*(7*A**2-4*B)/1024) == 0
    # F=(1+a*t)^2. Every allowed correction has t-degree <=3 at y^2.
    correction = sum(s.Symbol(f"h{i}")*t**i for i in range(1, 4))
    obs = (R(3, 2)*(1+a*t)*correction).expand().coeff(t, 5)
    obs += c*s.binomial(R(7, 2), 5)*a**5
    assert obs == R(3, 2)*a**5
    print("A22: invariant obstruction [z^5 y^-1] =", obs)


def poly(p):
    return s.Poly(p, x, z, y, domain=s.QQ)


def reduce_x(p):
    return p.rem(poly(x**2 + 3))


def check_ordinary_model():
    h = -5*x-R(7, 3)
    k = R(121, 3)*x+R(157, 9)
    l = -R(1480, 3)*x-R(3452, 27)
    f = poly(y**8 + 2*z*y**5 + z**2*y**2*(1+(x-1)*y)
             + z**3*(x+h*y+k*y**2+l*y**3))
    # Laurent coefficients of H(f^(1/4)) directly from the two binomial sums.
    q = {}
    u = f - poly(y**8)
    power = poly(1)
    for j in range(8):
        for (ix, iz, iy), val in power.terms():
            if iz > 7:
                continue
            for deg, scale in [(6, 1), (7, c)]:
                key = (ix, iz, iy + 2*deg - 8*j)
                term = val*scale*s.binomial(R(deg, 4), j)
                q[key] = q.get(key, 0) + term
        if j < 7:
            power = reduce_x(power*u)
    polar = {(i, j, k): v for (i, j, k), v in q.items()
             if v and ((j < 7 and k < 0) or (j == 7 and k <= -7))}
    assert polar == {(0, 7, -7): -R(27, 112)}, polar
    g = poly(sum(v*x**i*z**j*y**k for (i, j, k), v in q.items() if j < 7 and v))
    jac = reduce_x(f.diff(z)*g.diff(y) - f.diff(y)*g.diff(z))
    assert all(j >= 6 for (i, j, k), v in jac.terms())
    assert jac.coeff_monomial(z**6) == -R(27, 2)
    assert jac.as_expr().subs(z, 1).has(y)  # no claim of an exact monomial
    print("A22: unrestricted model has [z^7 y^-7] = -27/112 and [z^6 y^0]J = -27/2")


if __name__ == "__main__":
    check_fourth_volume()
    check_normalized()
    check_invariant_obstruction()
    check_ordinary_model()
