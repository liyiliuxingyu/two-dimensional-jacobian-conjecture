"""G151a. Solve the top six coefficients before normalizing delta."""

import sympy as s

w, t, r, eta, delta, beta, alpha, x = s.symbols("w t r eta delta beta alpha x")
j1, j2, j3, j4, j5 = js = s.symbols("j1:6")
h = eta / (2*w) + t*w + r*w**2
d = -eta**2 / (4*w) + delta + sum(v*w**i for i, v in enumerate(js, 1))

# G149a: eliminate A' without dividing by d.
g = s.expand(
    2*w*d*d.diff(w) - d**2 + (delta - 3*eta*h + 6*w*h**2)*d
    - 3*w*(alpha - beta*h + delta*h**2 - eta*h**3 + w*h**4)
)
assert s.expand(g.coeff(w, 10) - 3*(j5 + r**2)*(3*j5 - r**2)) == 0

for c in (s.Rational(1, 3), s.Integer(-1)):
    sol = {j5: c*r**2}
    for n, u in zip(range(9, 4, -1), (j4, j3, j2, j1, delta), strict=True):
        p = s.expand(g.coeff(w, n).subs(sol))
        a = p.coeff(u)
        assert a == (9*c + 3 if n == 5 else (2*n - 2)*c + 6)*r**2 and a != 0
        sol[u] = s.factor(-p.subs(u, 0)/a)
        assert s.cancel(p.subs(u, sol[u])) == 0
    assert s.cancel(sol[j1].subs(t, 0)) == 0
    sol[beta] = -eta*sol[j1]/3
    sol[alpha] = sol[delta]*sol[j1]/3
    print("c =", c, "j1 =", sol[j1])
    polys = []
    for n in (4, 3):
        value = s.factor(g.coeff(w, n).subs(sol))
        # t is nonzero since j1 = d_2 is nonzero.
        expr = s.cancel(value.subs(eta, x*t**3/r**2)*r**(6-n)/t**(10-n))
        assert expr.free_symbols == {x}
        f = s.Poly(expr, x, domain=s.QQ).clear_denoms(convert=True)[1].primitive()[1]
        polys.append(f if f.LC() > 0 else -f)
        print("w^%d:" % n, polys[-1].as_expr())
    res = s.resultant(*polys, x)
    assert res % 7 == (3 if c > 0 else 6)
    print("resultant =", res, "mod 7 =", res % 7)
