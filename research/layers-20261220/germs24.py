"""G457-461: local examples, the delayed characteristic and formal corrections."""
from fractions import Fraction as Q
import sympy as S

if not __debug__:
    raise RuntimeError("Enable assertions")

u, t, z, s = S.symbols("u t z s")


def jac(f, g, x=z):
    return S.expand(S.diff(f, x)*S.diff(g, t)-S.diff(f, t)*S.diff(g, x))


def mixed():
    first = t**2+z**3, t**3+S.Rational(3, 2)*t*z**3
    second = t**4+t*z**2, t**6+S.Rational(3, 2)*t**3*z**2+S.Rational(3, 8)*z**4
    for (x, y), m, scalar in [(first, 1, 9), (second, 2, -3)]:
        assert jac(x, y)*2 == scalar*z**5
        assert (x.subs(z, 0), y.subs(z, 0)) == (t**(2*m), t**(3*m))
    print("G457 doubled determinants:", 2*jac(*first), 2*jac(*second))


def right_inverse(f):
    # Work monomial by monomial, explicitly collecting all discarded terms.
    result = tail = 0
    for (i, j), c in S.Poly(f, u, t).terms():
        while i > 0:
            result += c*t**(j+1)*u**(i-1)/(2*(j+1))
            c *= S.Rational(4*(i-1), j+1)
            j += 8
            i -= 2
        if i != 0:
            assert c == 0
            continue
        if (j+1) % 8:
            tail += c*t**j
            continue
        while j >= 7:
            result -= c*t**(j-7)*u**(i+1)/(8*(i+1))
            c *= S.Rational(j-7, 4*(i+1))
            j -= 8
            i += 2
        assert c == 0
    return S.expand(result), S.expand(tail)


def delayed():
    x, y, v, w = S.symbols("x y v w")
    U = u**2+t**8
    rhs = (u+t**3)**5*(1+x*t**2+y*t**4+v*t**6+w*t*u)
    V, remainder = right_inverse(rhs)
    assert S.expand(jac(U, V, u)+remainder-rhs) == 0
    written = ((4+x)*t**17+(5+10*x/3+y)*t**19 +
               (20*x/7+20*y/7+v+10*w/7)*t**21+(4*v/3+8*w/3)*t**25)
    assert S.expand(remainder-written) == 0
    params, = S.solve(S.Poly(remainder, t).all_coeffs(), [x, y, v, w], dict=True)
    assert params == {x: -4, y: S.Rational(25, 3), v: -S.Rational(130, 3), w: S.Rational(65, 3)}
    V = S.expand(V.subs(params))
    assert S.expand(jac(U, V, u)-rhs.subs(params)) == 0
    U0, V0 = (S.expand(p.subs(u, -t**3)) for p in (U, V))
    assert U0 == t**6+t**8
    assert S.Poly(V0, t).coeff_monomial(t**13) == S.Rational(205, 728)
    difference = S.series(V0-t**9*(1+t**2)**S.Rational(3, 2)/12,
                          t, 0, 15).removeO()
    assert difference == S.Rational(729, 2912)*t**13
    assert S.gcd_list([6, 9, 13]) == 1
    print("G460 unique parameters:", tuple(params[k] for k in (x, y, v, w)))
    print("G460 polynomial V =", V)
    print("G460 restriction V =", V0)
    print("G460 first difference after U^(3/2)/12:", difference)


def check_axis():
    phi = t**3-3*t
    f, g = s**3-12*s, S.Rational(3, 4)*s**4-6*s**2
    assert S.diff(g, s) == S.expand(s*S.diff(f, s))
    for v in (-2, 2):
        assert S.expand(phi-v-(t-v)*(t+S.Rational(v, 2))**2) == 0
        assert S.Poly(f.subs(s, s+v)-f.subs(s, v), s).terms()[-1][0] == (2,)
        rotated = g-v*f
        assert S.Poly(rotated.subs(s, s+v)-rotated.subs(s, v), s).terms()[-1][0] == (3,)
    F, G = f.subs(s, phi), g.subs(s, phi)
    common = S.gcd(S.diff(F, t), S.diff(G, t), t).as_poly(t).monic().as_expr()
    assert S.expand(common-(t**2-4)*(t**2-1)**3) == 0
    print("G461 monic tangent gcd:", S.factor(common))
    # CRT at all four points with the actual tangent multiplicities.
    from sympy.polys.polytools import invert
    base = [(-2, 1), (-1, 3), (1, 3), (2, 1)]
    local = {(a, k): sum((a+1)**(j+1)*(t-a)**j for j in range(k)) for a, k in base}
    out = 0
    for a, k in base:
        modulus = (t-a)**k
        cofactor = S.div(common, modulus, t)[0]
        out += cofactor*invert(cofactor, modulus, t)*local[a, k]
    out = S.rem(out, common, t)
    assert S.degree(out, t) < 8
    for a, k in base:
        assert S.rem(out-local[a, k], (t-a)**k, t) == 0


def correction():
    # G461a with T=t(1+c z^k).  Z^e is computed by integration.
    # Check (d(Z^e)/dz)(1+c z^k)=e*z^(e-1) at every available order.
    tests = 0
    for e in range(2, 17):
        for k in range(1, 13):
            for c in (-3, 1, 5):
                last = 32
                roots = [Q(e*(-c)**i, e+i*k) for i in range(last)]
                for i in range(last):
                    value = (e+k*i)*roots[i]
                    if i:
                        value += c*(e+k*(i-1))*roots[i-1]
                    assert value == (e if i == 0 else 0)
                    tests += 1
    print("G461 triangular coordinate correction coefficients:", tests)


if __name__ == "__main__":
    mixed()
    delayed()
    check_axis()
    correction()
