"""G4062--4066. Polynomial identities over QQ, including the small terms."""
from sympy import expand, symbols, diff, factor, Rational


def jac(F, G, Q, A):
    return expand(F.diff(Q)*G.diff(A)-F.diff(A)*G.diff(Q))


def main():
    Q, A, a, h, c, g, g1, delta, alpha, u = symbols(
        "Q A a h c g g1 delta alpha u")
    S, T = (Q+g1+A)/2, (Q+g1-A)/2
    B = Q+g1
    L = lambda z: Q*z**4-g*z**2+delta*z+alpha
    even = Q*(B**4+6*B**2*A**2+A**4)-4*g*(B**2+A**2)+8*delta*B+16*alpha
    odd = 4*A*(Q*(B**3+B*A**2)-2*g*B+2*delta)
    assert expand(8*(L(S)+L(T))-even) == 0
    assert expand(8*(L(S)-L(T))-odd) == 0
    F = a*Q**3/3+h*Q**2/2+c*Q
    V = F+Q*A**2
    v1, v2 = symbols("v1 v2")
    v = v1*Q+v2*Q**2
    e = sum(z*Q**i for i, z in enumerate(symbols("e0:5")))
    E = e+v*A**2
    J = jac(V, E, Q, A)
    assert expand(J-2*A*(diff(F, Q)*v-Q*diff(e, Q)+(v-Q*diff(v, Q))*A**2)) == 0
    assert expand(J-odd).coeff(A, 3).coeff(Q, 1) == -4*g1
    assert expand(J-odd).subs({Q: 0, g1: 0}).coeff(A, 1) == -8*delta
    print("Jac(V,E): Q*A^3 forces g1=0; A at Q=0 then forces delta=0")
    d = -4*g+3*c*Q+h*Q**2+(3*a-6)*Q**3/5
    D = A*d+u*Q*A**3
    K = jac(V, D, Q, A)
    assert expand(K-diff(F,Q)*d-(d-2*Q*diff(d,Q)+3*u*Q*diff(F,Q))*A**2-u*Q*A**4) == 0
    res = expand((K-even).subs({u: 1, g1: 0, delta: 0}))
    assert A not in res.free_symbols
    coeff = [factor(res.coeff(Q, j)) for j in (5, 4, 1, 0)]
    assert expand(5*coeff[0]-(3*a*a-6*a-5)) == 0
    assert expand(5*coeff[1]-h*(8*a-6)) == 0
    assert coeff[0].subs(a, Rational(3,4)) == Rational(-25,16)
    assert coeff[2].subs(h, 0) == 3*c**2
    assert coeff[3].subs(c, 0) == -16*alpha
    print("Jac(V,D): residual coefficients Q^(5,4,1,0) =", coeff)
    print("h=0, c=0 forces alpha=0")


if __name__ == "__main__":
    main()
