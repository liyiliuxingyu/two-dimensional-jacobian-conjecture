"""Exact identities for D_{a,t} and the shared leading coefficient test."""
from sympy import Poly, cancel, expand, symbols

a, c, b, k, s, u, y, L, H = symbols("a c b k s u y L H")


def equation(coefficient, cube_root):
    return (L**3 - coefficient * H**2)**3 - cube_root**3 * L**4 * H**2


def leading_part(expression):
    terms = Poly(expression, L, H).terms()
    weight = max(2*i + 3*j for (i, j), _ in terms)
    return sum(
        coeff * L**i * H**j
        for (i, j), coeff in terms
        if 2*i + 3*j == weight
    )


ell = a*s**6 + b*s**2
height = a*s**9 + b*s**5
curve = equation(a, b)
assert expand(curve.subs({L: ell, H: height})) == 0
ratio = cancel(ell**3 / height**2)
slope = cancel(height / ell)
assert cancel(ratio - a - b/s**4) == 0
assert slope == s**3
assert cancel(b / ((ratio - a)*slope)) == s

# Check the two reverse substitutions modulo y^4 (u-a)^3 = b^3.
inverse = b / ((u-a)*y)
relation = Poly(y**4*(u-a)**3 - b**3, b)
for difference in (inverse**3-y, a+b/inverse**4-u):
    numerator = cancel(difference).as_numer_denom()[0]
    assert Poly(numerator, b).rem(relation).is_zero

assert expand(leading_part(curve) - (L**3-a*H**2)**3) == 0
mixed = curve * equation(c, k)
expected = ((L**3-a*H**2)*(L**3-c*H**2))**3
assert expand(leading_part(mixed)-expected) == 0
print("Verified both parameter directions, the limit identity, and both weighted leading forms.")
