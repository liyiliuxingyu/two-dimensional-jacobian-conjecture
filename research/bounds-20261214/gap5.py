"""A26-27: finite Laurent truncations and angular identities over QQ."""
import sympy as sp
from math import gcd
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions are required")
z, y, u = sp.symbols('z y u')


def truncated(f, g, z0):
    """Uniquely subtract powers (f( z0, y ))^(j/M) down to 2-M."""
    f, g = f.subs(z, z0), g.subs(z, z0)
    M = sp.degree(f, y)
    s = sp.expand(u**M*f.subs(y, 1/u)-1)
    assert s.subs(u, 0) == 0
    residual = sp.expand(g.subs(y, 1/u))
    h = {}
    for j in range(int(sp.degree(g, y)), 1-int(M), -1):
        c = residual.coeff(u, -j)
        if c == 0:
            continue
        h[j] = c
        # s has order at least one. Higher powers affect no tested term.
        trunc = sp.series((1+s)**sp.Rational(j, M), u, 0, int(M+j-1))
        residual = sp.expand(residual-c*u**(-j)*trunc.removeO())
    assert all(residual.coeff(u, i) == 0
               for i in range(-int(sp.degree(g, y)), int(M)-1))
    return h


def J(f, g):
    return sp.expand(f.diff(z)*g.diff(y)-f.diff(y)*g.diff(z))


for k, b in product(range(2, 5), range(2, 5)):
    g = z+y**k
    f = g**b+y
    M = k*b
    c = 1-M+k
    assert J(f, g) == -1
    for value in [0, -2, 3]:
        h = truncated(f, g, value)
        assert h == {k: 1, c: -sp.Rational(1, b)}
        assert gcd(M, k) == k and h[c]*(-1)*(-b) == -1
print("A26: 9 iterated triangular automorphisms at 3 slice values, all with a negative term.")
for M in range(2, 7):
    f = z + y**M + (M-2)*y
    g = y + f**2
    assert J(f, g) == 1
    for value in [-1, 2]:
        h = truncated(f, g, value)
        assert gcd(int(M), *(j for j in h if j > 0)) == 1
print("A26: 5 positive gcd tests at 2 slice values.")

a, b, k, theta, h, q = sp.symbols("a b k theta h q")
M = a+k*b
c = 1-M+k
T = M/k
D = c/k
# q represents Y^k; P=hY(q-theta).
left = T*h*((k+1)*q-theta)-(T+D)*h*(a*(q-theta)+k*b*q)
assert sp.simplify(left-h*theta*(a-b)) == 0
# Coefficient of Y^(c-k) in R - h F^(c/M).
w = h*theta*(b-1+b*c/M)
assert sp.simplify(w+left/M) == 0
print("A27: two rational identities in the angular equation and leading Laurent coefficient.")
