"""Exact integer-polynomial checks for the cubic normalization example."""
from sympy import Matrix, Poly, ZZ, diff, expand, symbols

x, y, z, T = symbols("x y z T")
f = z**3 + x*z + y
h = T*(T+x)**2 - y**2

def cubic_discriminant(poly, variable):
    coeff = Poly(poly, variable).all_coeffs()
    deriv = Poly(diff(poly, variable), variable).all_coeffs()
    rows = [[0]*i + coeff + [0]*(1-i) for i in range(2)]
    rows += [[0]*i + deriv + [0]*(2-i) for i in range(3)]
    return expand(-Matrix(rows).det())

def reduce_z(expr):
    return Poly(expr,z,domain=ZZ[x,y]).rem(Poly(f,z,domain=ZZ[x,y]))

disc = -4*x**3 - 27*y**2
assert cubic_discriminant(f,z) == disc
assert cubic_discriminant(h,T) == expand(y**2*disc)
basis = Matrix([[reduce_z(a).nth(i) for a in (1,z**2,z**4)] for i in range(3)])
assert basis.det() == y
assert reduce_z(h.subs(T,z**2)).is_zero
assert expand(diff(h,T).subs(T,z**2) - (3*z**2+x)*(z**2+x)) == 0
print("Smith index determinant =", basis.det())
print("cubic discriminant =", disc)
print("power-basis discriminant ratio = y**2")

s = symbols("s")
L = s**6 + s**2
H5 = 5*s**9 + 3*s**5
assert expand(2*diff(H5,s) - 15*s**3*diff(L,s)) == 0
assert expand(L-(s**3)**2) == s**2
print("degree bounds in the specified target coordinates:", 4*9+2, (4+2)*9)
