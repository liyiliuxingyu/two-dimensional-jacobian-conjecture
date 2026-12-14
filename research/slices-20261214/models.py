"""Exact tests for C8--C11. The polynomial example uses a quotient over QQ."""
from sympy import Poly, QQ, Rational as Q, binomial, cancel, diff, expand, gcd, symbols

if not __debug__:
    raise RuntimeError("Assertions are required")
x, y, u, l, v, z = symbols("x y u l v z")
P = 7*l**4 - 18*l**2 + 27


def mod(expr):
    return Poly(expand(expr), l, domain=QQ[x, y, u, v, z]).rem(
        Poly(P, l, domain=QQ[x, y, u, v, z])).as_expr()


def face_polynomial(n, b, h):
    p = 1
    for j in range(n):
        p = expand((l*l-1)*diff(p, l) + 2*(Q(b, h)-j)*l*p)
    return Poly(p, l, domain=QQ)


def polynomial_pair():
    p10, p11 = (face_polynomial(4, b, 6) for b in (10, 11))
    assert p10.monic() == Poly(P, l, domain=QQ).monic()
    assert p10.gcd(p10.diff()).degree() == p10.gcd(p11).degree() == 0
    q = u**3-l*u**2+(6*l**2-9)*u/7+(-2*l**3+3*l)/5
    assert mod(3*(1-u**2)*diff(q, u) + 10*u*q - (u-l)**4) == 0
    assert expand(q.subs(u, l) - 8*l*(2*l**2-3)/35) == 0
    assert gcd(q.subs(u, l)*(l*l-1), P) == 1
    inv = Poly(l*l-1, l, domain=QQ).invert(Poly(P, l, domain=QQ)).as_expr()
    T = sum(binomial(Q(13, 6), i) * ((2*l*v+v*v)*inv)**i for i in range(5))
    coeffs = Poly(mod(T), v)
    T = mod(sum(coeffs.nth(i)*(u-l)**i for i in range(5)))
    f = x*x-y**6
    g = mod(cancel((y**10*q/2+y**13*T).subs(u, x/y**3)))
    assert mod(g.subs(x, l*y**3) - y**10*q.subs(u, l)/2-y**13) == 0
    jac = mod(diff(f, x)*diff(g, y)-diff(f, y)*diff(g, x))
    # Division by a monic polynomial in x, then reduce coefficients modulo P.
    unit, rem = Poly(jac, x, domain=QQ[l, y]).div(
        Poly((x-l*y**3)**4, x, domain=QQ[l, y]), auto=False)
    assert mod(rem.as_expr()) == 0
    V = mod(unit.as_expr())
    assert V.subs({x: 0, y: 0}) == 1
    assert all(3*i+j == 3 for i, j in Poly(V-1, x, y).monoms())
    print("C9a: gcd(P10,P11)=1; (6;10,13) exact unit", V)


def checks():
    s = symbols("s")
    # C15: shifted binomial coefficients, computed before specialization.
    fourth = sum(binomial(s, 4-j)*binomial(4-j, j)*l**j for j in range(3))
    fifth = sum(binomial(s, 5-j)*binomial(5-j, j)*l**j for j in range(3))
    S = l**2+(s-2)*l+(s-2)*(s-3)/12
    assert expand((fourth-binomial(s, 2)*S).expand(func=True)) == 0
    assert expand(Poly(S, l).discriminant()-(s-2)*(2*s-3)/3) == 0
    for a in range(2, 17):
        p4, p5 = [Poly(q.subs(s, Q(3*a, 2*a+1)), l, domain=QQ)
                  for q in (fourth, fifth)]
        assert p4.degree() == 2 and p4.gcd(p5).degree() == 0
        assert face_polynomial(4, 3*a+1, 2*a).sqf_part().degree() == 4
    print("C15: general coefficient/discriminant; 15 tests per family.")
    f = y**3-z**3*y
    g = y**4-Q(4, 3)*z**3*y**2+Q(2, 9)*z**6
    assert expand(diff(f, z)*diff(g, y)-diff(f, y)*diff(g, z)) == Q(4, 3)*z**8
    assert [g.subs({z: v**2, y: j*v**3}) for j in (0, 1, -1)] == [
        Q(2, 9)*v**12, -v**12/9, -v**12/9]
    print("C12: 3 branches with intersection sum 18, not divisible by 4.")
    for p in (3, 5, 7):
        for n in range(4, 20, 2):
            b = p*(n-1)+1
            Pn = face_polynomial(n, b, 2*p)
            assert Pn.degree() == n
            assert all(Pn.eval(k) for k in (0, -1, 1))
            assert Pn.gcd(Pn.diff()).degree() == 0
    # C9b: d=2,h=5,j=5,n=7.  The first nonpolynomial coefficient
    # for H=s^10+s^13 is -5/(16u)+u^(13/2).
    R = 0
    for i in range(4):
        term = binomial(Q(5, 2), i)*(-1)**i*u**(5-2*i)
        if i < 3:
            assert diff(term, u, 7) == 0
        else:
            R = term + u**Q(13, 2)
    A = expand(u**8*diff(R, u, 7)).subs(u**Q(15, 2), v**15)
    A = Poly(A, v, domain=QQ)
    assert A.degree() == 15 and A.eval(0) and A.gcd(A.diff()).degree() == 0
    # C11: for f=(z+y^2)^2-y^5, t^2=z, tY=y, F0=(1+Y^2)^2,
    # W solves M F0 W' - D F0' W = constant, with D=13.
    F = (1+y*y)**2
    from sympy import linsolve
    a = symbols("a0:7")
    W = y/(1+y*y) + sum(a[j]*y**(2*j+1) for j in range(7))
    eq = Poly(cancel(4*F*diff(W, y)-13*diff(F, y)*W), y)
    sol, = linsolve([eq.nth(i) for i in range(1, eq.degree()+1)], *a)
    W = W.subs(dict(zip(a, sol)))
    assert cancel(4*F*diff(W, y)-13*diff(F, y)*W).is_number
    assert cancel(4*F*diff(W, y)-13*diff(F, y)*W) != 0
    print("C9a: 24 simple-root tests. C9b: 15 marked roots. C11: rational ODE checked.")


if __name__ == "__main__":
    polynomial_pair()
    checks()
