"""Local normalization experiments. No global Keller map is asserted."""
import sympy as sp

s, v, u, w, t = sp.symbols("s v u w t")
def model(f, e, expected):
    U = s+f
    integrand = -(u-f.subs(v, t))**(e-1)
    V = sp.expand(sp.integrate(integrand, (t, 0, v)).subs(u, U))
    J = sp.expand(U.diff(s)*V.diff(v)-U.diff(v)*V.diff(s))
    assert J == -s**(e-1)
    U0, V0 = U.subs(s, 0), V.subs(s, 0)
    gamma = sp.resultant(u-U0, w-V0, v)
    assert sp.gcd(gamma, gamma.diff(w)) == 1
    pull = sp.Poly(gamma.subs({u: U, w: V}).expand(), s)
    assert all(pull.nth(i) == 0 for i in range(e))
    residue = pull.nth(e)
    polar = gamma.diff(w).subs({u: U0, w: V0})
    assert sp.expand(polar - e*U0.diff(v)*residue) == 0
    monic = sp.Poly(residue, v, domain=sp.QQ).monic().as_expr()
    assert sp.expand(monic-expected) == 0
    print("f =", f, "E =", e, "normalized leading coefficient =", sp.factor(monic))
    return U0, V0, monic

for m, e in [(2, 2), (2, 3), (3, 2), (3, 3), (4, 2), (5, 2)]:
    n = m*(e-1)+1
    model(v**m, e, v**((m-1)*(n-1)))
f, g, c = model(v**3 - 3*v, 2, (v**2-1)**2*(v**2-3))
assert sp.Poly(sp.gcd(f.diff(v), g.diff(v)), v).monic().as_expr() == v**2-1
a = sp.sqrt(3)
assert all(sp.expand(p.subs(v, a)-p.subs(v, -a)) == 0 for p in [f, g])
assert sp.expand((f.diff(v).subs(v, a)*g.diff(v).subs(v, -a)
                 -f.diff(v).subs(v, -a)*g.diff(v).subs(v, a))) != 0
assert sp.degree(c, v) - sp.degree((v**2-1)**2, v) == 2
print("Two cusps and a transverse double point account for total degree 6.")

# Formal inverse along X=0 with k_0(v)=v and H(s)=s^E.
# Use U=X+(Y+X^2)^4, V=Y+X^2; then [U,V]=1.
for e in (1, 2, 5):
    A, B = s**e + (v*(1+s)+s+s**(2*e))**4, v*(1+s)+s+s**(2*e)
    assert sp.expand(A.diff(s)*B.diff(v)-A.diff(v)*B.diff(s)-e*s**(e-1)*(1+s)) == 0
    xf, yf = 0, v
    for n in range(1, 13):
        coeff = lambda p: sp.expand(p).coeff(s, n)
        r1 = coeff(A-xf-(yf+xf**2)**4)
        r2 = coeff(B-yf-xf**2)
        h = sp.expand(r1-4*v**3*r2)
        assert not h.has(v) and sp.degree(r2, v) <= 1
        xf += h*s**n
        yf += r2*s**n
    assert (xf, yf.expand()) == (s**e, v+s*v+s)
print("Three order-12 inverse checks passed.")
