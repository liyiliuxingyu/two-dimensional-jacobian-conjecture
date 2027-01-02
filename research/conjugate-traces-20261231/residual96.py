"""Exact residue and critical-point tests; no polynomial Keller pair is assumed."""
import sympy as sy

x, z, q, t = sy.symbols("x z q t")
checked = 0
lowram = 0
for r, s in [(1, 1), (2, 1), (3, 1), (2, 3), (4, 5)]:
    m = r+s
    for d, b, e in [(2, 3, 11), (3, 2, 17), (5, 1, 29)]:
        B = b*e
        a, c = -s, r
        weights = {a: B-b*d*r, c: B-b*d*s, 0: B+b*d*m}
        assert sum(weights.values()) == 3*B
        assert all(0 < w < B and B % (B-w) != 0
                   for u, w in weights.items() if u)
        num, den = (x-a)**r*(x-c)**s, x**m
        Q = num/den
        R = sy.cancel(e*Q/(d*sy.diff(Q, x)))
        assert sy.degree(R, x) == 3
        assert sy.cancel(sy.diff(R, x)-R*sum(sy.Rational(w, B)/(x-u)
                         for u, w in weights.items())) == 1
        # Same divisor and normalized value at infinity for Z_0 and Q^d.
        for root, ordq in [(a, r), (c, s), (0, -m)]:
            assert R.subs(x, root) == 0
            assert e-weights[root]//b == d*ordq
            assert sy.diff(R, x).subs(x, root) == sy.Rational(e, d*ordq)
        delta = sy.Poly(den-num, x)
        assert delta.degree() == m-2
        assert sy.gcd(delta, delta.diff()).degree() == 0
        assert delta.eval(0) != 0
        h1 = z**m-q*delta.as_expr().subs(x, z)
        assert sy.cancel(h1.subs({q: 1/(1-Q), z: x})) == 0
        for fixed in (0, 1, 4):
            h = sy.Poly(h1*z**fixed, z)
            k = fixed+m
            assert h.LC() == 1 and h.degree() == k
            assert sy.diff(h.nth(k-1), q) == 0
            assert sy.diff(h.nth(k-2), q) == -delta.LC()
            checked += 1
        lowram += int(m > 2)
        if m > 2:
            assert max(r, s) >= 2
        else:
            assert sy.cancel(1/(1-Q)) == x**2
    print("zero orders", (r, s), "degree", m,
          "simple finite roots over 1", delta.degree())
assert (checked, lowram) == (45, 12)
print("Cases:", checked, "ramified low-root models:", lowram)
print("All checks are on one-variable data only.")
