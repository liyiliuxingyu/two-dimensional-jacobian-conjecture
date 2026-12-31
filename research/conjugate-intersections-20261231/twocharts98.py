"""Algebra tests for the two-chart ring. No candidate Keller pair is assumed."""
from sympy import symbols, diff, expand, cancel, fraction, Poly, Function, Rational

v, z, u = symbols("v z u")
H = Function("H")(z)
r = Function("r")(z)
w = r*v
d = v*(w-H)

def bracket(f, g):
    return diff(f, v)*diff(g, z) - diff(f, z)*diff(g, v)

assert expand(bracket(w,z)-r) == 0
assert expand(bracket(d,z)-2*w+H) == 0
assert expand(bracket(w,d)+diff(r,z)*d+diff(H,z)*w) == 0
assert expand(w*(w-H)-r*d) == 0
assert cancel(d.subs(v, u+H/r)-u*(r*u+H)) == 0
assert expand((2*w-H)**2-H**2-4*r*d) == 0
print("symbolic equation, chart and brackets OK")

def regular(expr):
    den = fraction(cancel(expr))[1]
    return not den.free_symbols

count = 0
for a in range(2, 15):
    c = [(j+2)*(-1)**j for j in range(a-1)]
    H0 = sum(p*z**j for j,p in enumerate(c))
    h = H0/z**a
    L = sum(Rational(p,j-a+1)*z**(j-a+1) for j,p in enumerate(c))
    assert expand(diff(L,z)-h) == 0
    # Compute only the principal part, with exact rational arithmetic.
    g = []
    for j,p in enumerate(c):
        g.append((Rational(p,j-a+1)-sum(c[k]*g[j-k] for k in range(1,j+1)))/c[0])
    G = sum(p*z**(j-a+1) for j,p in enumerate(g))
    assert regular(G*z**a)
    assert regular(G*H0-L)
    w0 = z**a*v
    d0 = v*(w0-H0)
    assert regular(w0.subs(v,u+h))
    assert regular(d0.subs(v,u+h))
    # Avoid expanding an ordinary expression with many repeated terms.
    d1, w1 = Poly(d0,v), Poly(w0,v)
    for n in range(17):
        f = d1**(n//2)*w1**(n%2)
        assert f.degree() == n
        assert f.LC() == z**(a*((n+1)//2))
        count += 1
print("principal-part checks", 13, "normal-form leading terms", count)
print("This is finite testing of identities, not an existence test.")
