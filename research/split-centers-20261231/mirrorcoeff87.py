"""G5641--G5647. Rational and cyclotomic identities for the two normalized rows."""
from sympy import (Poly, Rational, cyclotomic_poly, diff, expand, factor, series,
                   simplify, sqrt, symbols)
y, c, b, p, t, u = symbols("y c b p t u", nonzero=True)
b = (y+1/y)/(2*sqrt(c))
w = -(y**4-2+y**-4)/(16*c)
assert simplify(b**2-c*b**4-w)==0
z = symbols("z")
f = (1+u**2)**-1*(1-2*u**4+u**8)**z
assert series(f, u, 0, 4).removeO() == 1-u**2
print("uniformization and order-two correction matched")
# L(y)=(3y-y^3)/2, H(y)=y/sqrt(1-y^2), (dH/dp)^2.
L = (3*y-y**3)/2
H = y/sqrt(1-y**2)
assert simplify((diff(H,y)/diff(L,y))**2 - 4/(9*(1-y**2)**5)) == 0
print("square of normalized derivative at y=-2:", factor((diff(H,y)/diff(L,y))**2).subs(y,-2))
v, o, r, C, s0, s1, sa, sb = symbols("v o r C s0 s1 sa sb", nonzero=True)
relative = -v*o*C*sb/(o*s0)
total = (o+r)*v*C*s1 + (o+r)*sa*relative
assert simplify(total - (o+r)*v*C*(s1-sa*sb/s0)) == 0
print("both derivative contributions matched")

# Illustrate the possible vanishing of K at the level of subsets.
# These are not admissible components: we do not impose the earlier trace constraints.
a, v, g = 3, 6, 24
E, r = 4*v+a, g*a//v
assert g*a % 5 == 2 and E>8*a and r>0 and r%2 == 0
N = 8*g
X = symbols('X')
phi = Poly(cyclotomic_poly(N, X), X)
def val(indices,n):
    return Poly(sum(X**((i*n)%N) for i in indices), X).rem(phi)
def test(indices):
    assert val(indices,1)
    det = val(indices,1)*val(indices,1+4*g) - val(indices,1+r)*val(indices,1-r+4*g)
    return det.rem(phi).is_zero

for I, zero in [([0], True), ([0,1], False), ([0,16], True)]:
    assert test(I) == zero
    assert val(I,2)
    print("indices", I, "K=0", zero, "second Fourier coefficient nonzero")
