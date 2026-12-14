"""Algebraic checks for A60--62. Python 3.12 and SymPy 1.14, without -O."""
from sympy import Rational, cancel, diff, expand, isprime, symbols

if not __debug__:
    raise RuntimeError("Enable assertions")


def equality_at_zero():
    t, l, i, x, e, gamma = symbols("t l i x e gamma")
    f, g, df, dg, f0, fi, z = symbols("f g df dg f0 fi z")
    # df and dg stand for x*f' and x*g'. Suppress the factor x^(3*t).
    W = 4*g*(t*f+df)-(2*l*g+2*t*g+dg)*f
    low = W.subs({g: f**2, dg: 2*f*df})
    assert expand(low-(2*t-2*l)*f**3-2*f**2*df) == 0
    jet = expand(low.subs({f: f0+fi*z, df: i*fi*z})).coeff(z, 1)
    assert expand(jet-2*(i-3*(l-t))*f0**2*fi) == 0
    # At a nonzero root of f, A=x^(2*t)*g=-4*e*x/3. Use y=x^(2*t).
    y, fp = symbols("y fp")
    value = W.subs({f: 0, df: x*fp, g: -4*e*x/(3*y)})
    assert cancel(3*y*(gamma-value)/x**2-(16*e*fp+3*gamma*y/x**2)) == 0
    print("A60: factored derivative, first positive term and root identity verified.")


def polynomial_identities():
    x, N, h, e, c, lam = symbols("x N h e c lam")
    A, C, U, dA, dC, dU, W = symbols("A C U dA dC dU W")
    b = C-h/2
    B = b**2+h*b-2*e*x/3
    L = b**4+2*h*b**3-4*e*x*b**2+8*c*x**2*b-16*lam*x**3
    E = C**4-L
    T = N*A+dA
    g2 = 3*h**2/2+4*e*x
    g1 = -h**3-4*e*h*x-8*c*x**2
    g0 = 3*h**4/16+e*h**2*x+4*c*h*x**2+16*lam*x**3
    assert expand(E-g2*C**2-g1*C-g0) == 0

    # Euler derivatives dA=x*A', etc. From (51), dU=N*U+3*A/2-3*B.
    def theta(F):
        return x*diff(F, x)+dA*diff(F, A)+dC*diff(F, C)+dU*diff(F, U)

    V = E+A*U
    lhs = (A*theta(V)-T*V).subs(dU, N*U+3*A/2-3*B)
    rhs = A*theta(E)-T*E+A**2*(3*A/2-3*B)
    assert expand(lhs-rhs) == 0
    S = W*C+3*A**2-A*theta(g2)+T*g2/2
    H = A*theta(g1)-3*T*g1/4+W*g2/2
    Q = A*theta(g0)-T*g0+W*g1/4+3*A**3/2+3*A**2*(h**2/4+2*e*x/3)
    assert expand(W*C**3-rhs.subs(dC, (W+T*C)/(4*A))-(C**2*S-C*H-Q)) == 0

    # 2*N=3 in the residue field. A, C and W have zero linear terms.
    S0 = S.subs(N, Rational(3, 2))
    jet = S0.subs({A: h**2, C: -h/2, W: 3*h**3/4, dA: 0})
    assert expand(jet-15*h**4/4+e*h**2*x) == 0
    assert expand(S0.subs(h, 0)-W*C-3*A**2-e*x*(2*dA-A)) == 0
    print("A61--62: V, E, C^2*S and both jets of S verified.")


def constant_derivative():
    h, eta, y, u, v, x, e, c, lam = symbols("h eta y u v x e c lam")
    C = h*(-Rational(1, 2)+u*y+v*y**2)
    V = expand(C**4-y**7*h**2*(1+eta*y))
    assert expand(V.coeff(y, 8)-h**2*(h**2*v**4-eta)) == 0
    assert expand(V.coeff(y, 7)-h**2*(4*h**2*v**3*u-1)) == 0
    assert expand(V.coeff(y, 6)-h**4*(-2*v**3+6*v**2*u**2)) == 0
    b = cancel((C-h/2).subs({u: 4*eta/3, v: 16*eta**2/3, y: -1/eta}))
    assert b == 3*h
    L = b**4+2*h*b**3-4*e*x*b**2+8*c*x**2*b-16*lam*x**3
    assert expand(L-135*h**4+36*e*h**2*x-24*c*h*x**2+16*lam*x**3) == 0
    print("A61: coefficients of y^8, y^7, y^6 and the cubic at A=0 verified.")


def degree_checks():
    total = first = second = bound = 0
    for l in range(3, 501):
        p = 4*l-3
        if not isprime(p):
            continue
        assert p > 5 and (4*l-3) % p == 0
        for s in range(2, l):
            a = 4*s-2*l
            m = 7*s-4*l
            if a < 2 or m < 0:
                continue
            total += 1
            assert m == 2*a-s and 4*s < p
            if m >= 6 and m % 3 == 0:
                first += 1
                t = m//3
                r = s-t
                assert 2 <= t <= s and 0 < 2*(l-t) < p
                assert r % 4 == 0 and 0 < r < l-t and 3*(l-t) < p
                assert r != 2*t-1
            if m == 0:
                second += 1
                assert s == 2*a and 2*l == 7*a and p == 14*a-3
                assert 4 <= a < p and p % 7 != 0
                assert max(a+2*s+1, 3*a, 2*a+1) == 5*a+1
            if m >= 2:
                bound += 1
                assert max(a+s+2, m+1+s, a+3, m+2, 3*a, 2*a+1) == 3*a
                assert 3*a-2*s == 10*s-6*l
                assert 0 < 4*s-1 < p
    print(f"A60--62: l<=500 degree pairs={total} first={first} second={second} bound={bound}")


if __name__ == "__main__":
    equality_at_zero()
    constant_derivative()
    polynomial_identities()
    degree_checks()
