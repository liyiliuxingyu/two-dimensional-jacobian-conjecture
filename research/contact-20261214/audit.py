"""Exact checks for the scale audit. Run with assertions enabled."""
from fractions import Fraction as Q
from math import gcd

if not __debug__:
    raise RuntimeError("Run without -O")


def power_coeff(poly, power, deg):
    """Coefficient of w**deg in poly**power, truncated after each product."""
    row = [Q(1)] + [Q(0)] * deg
    for _ in range(power):
        row = [
            sum((c * row[k - i] for i, c in enumerate(poly[:k+1])), Q(0))
            for k in range(deg + 1)
        ]
    return row[deg] if deg >= 0 else Q(0)


def phi_coefficients(n):
    # v = s V,  w = s**(-4),  V**6+w V**2=1,  V(0)=1.
    V = [Q(1)]
    for k in range(1, n+1):
        V.append(-(power_coeff(V, 6, k) + power_coeff(V, 2, k-1)) / 6)
    for k in range(n+1):
        assert power_coeff(V, 6, k) + power_coeff(V, 2, k-1) == (k == 0)
    return [
        power_coeff(V, 9, k) + Q(3, 5) * power_coeff(V, 5, k-1)
        for k in range(n+1)
    ]


def rational_test():
    # Each Laurent monomial is represented as (coefficient, x-power, y-power).
    # For two monomials f,g their Jacobian is another monomial.
    def jac(f, g):
        c, i, j = f
        d, k, l = g
        return c * d * (i*l-j*k), i+k-1, j+l-1

    assert jac((1, 2, 1), (2, -1, 0)) == (2, 0, 0)
    # With X=2/(eta*z), Y=z**2/4, the images are eta**(-2), eta*z.
    def sub(i, j, c=1):
        return c * Q(2)**i * Q(1, 4)**j, -i, -i+2*j

    assert sub(2, 1) == (1, -2, 0)
    assert sub(-1, 0, 2) == (1, 1, 1)
    assert sub(1, 0) == (2, -1, -1)


if __name__ == "__main__":
    coeff = phi_coefficients(5)
    assert coeff[:4] == [1, Q(-9, 10), Q(3, 8), Q(-1, 16)]
    assert gcd(6, 9, 5) == 1
    print("Phi:", [(9 - 4*k, str(c)) for k, c in enumerate(coeff)])
    rational_test()
    print("Rational local model: J=2, X=2/(eta*z); checks passed.")
