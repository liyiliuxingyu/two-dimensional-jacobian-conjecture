"""Tests of sharpness for the quotient estimate, independent of Keller pairs."""
from sympy import Poly, cancel, diff, factor, symbols

t, y, z = symbols("t y z")
A = (t-1/t)/2
B = (t+1/t)/2
V = y**2-A**2
W = (y-A)**3*(y-B)
T = (y+A)**3*(y+B)
assert cancel(B**2-A**2-1) == 0
assert cancel(W*T-V**3*(V-1)) == 0
K = cancel((diff(V, t)*diff(W, y)-diff(V, y)*diff(W, t))/W)
assert K == cancel(6*diff(A, t)+2*diff(B, t))
forms = [Poly(cancel(g), y) for g in [W, V, T, K]]
assert [p.degree() for p in forms] == [4, 2, 4, 0]
G = Poly(cancel(W+T-2*V**2), y)
assert G.degree() == 2
assert factor(1+z**4-2*z**2) == (z-1)**2*(z+1)**2
print("K", factor(K))
print("G degree", G.degree(), "lead", factor(G.LC()))
for n in range(1, 10):
    assert (G**n).degree() == 4*n-2*n
    assert 2*(G**n).degree() == 4*n
print("sharp powers 1..9")
# This map is generically six-to-one.
# For fixed V use u=y-A and b=y-B. Then y+A=V/u, y+B=(V-1)/b.
# w = u^3 b, 2*y=u+V/u=b+(V-1)/b.
u, v, w = symbols("u v w")
rel = (v-1)*u**6-w*u**4-w*v*u**2+w**2
assert cancel(u**3*w*(w/u**3+(v-1)*u**3/w-u-v/u)-rel) == 0
assert Poly(rel.subs({v: 2, w: 3}), u).discriminant() != 0
print("generic inverse degree", Poly(rel, u).degree())
print("Exact comparison passed.")
