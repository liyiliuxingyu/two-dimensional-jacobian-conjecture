"""Exact coefficient elimination in G163f-g. No numerical root selection."""
import sympy as s
from sympy.polys.rings import ring


def determinant():
    p, W, R, A, B, C, D, e, j, m, n, k, l, b, c, g, h = s.symbols(
        "p W R A B C D e j m n k l b c g h")
    f = b+c*W
    X = R**3+3*p**4*f*R+p**5*j*R+p**6*(g+h*W+m*R)+p**7*(k+l*W)+p**8*n
    Y = R**2+p**4*f+p**5*e
    H = p*A+2*p**2*B+3*p**3*C+4*p**4*D

    def dw(T):
        return s.diff(T, W)+2*W*s.diff(T, R)

    def op(T, d):
        return p*s.diff(T, p)-H*s.diff(T, R)-d*T

    K = ((op(X, 9)*dw(Y)-dw(X)*op(Y, 6))/p**4).expand()
    Rval = W**2-1-A*p-B*p**2-C*p**3-D*p**4
    return s.Poly(K.subs(R, Rval), p, W, A, B, C, D, e, j, m, n, k, l,
                  b, c, g, h, domain=s.ZZ)


def verify():
    degree = 6
    x = s.symbols("x")
    modulus = s.Poly(x**4+14*x**2+1, x)
    assert modulus.is_irreducible
    field = s.QQ.alg_field_from_poly(modulus, "r")
    P, A, B, C, D, e, j = ring("A B C D e j", field)
    r = P(field.unit)
    c = (r**2-1)/2
    b = -(r**2+1)/2
    h = 1-r**3
    g = 1+r**3
    assert 4*b**2 == 3*c**2
    w = -2*b/c
    assert w**2 == P(3)

    def first(T, eps):
        return -j*T-(3*c*T+h)*eps*A/2

    k = (first(P.one, 1)+first(r, -1))/2
    l = (first(P.one, 1)-first(r, -1))/2

    def second(T, eps):
        t = -(e+c*eps*A/2)/(2*T)
        return -(3*T*t**2+(j+3*eps*A*c/2)*t+l*eps*A/2+
                 (3*c*T+h)*eps*((B+T)/2-A**2/8))

    m = (second(P.one, 1)-second(r, -1))/(1-r)
    n = second(P.one, 1)-m
    values = (A, B, C, D, e, j, m, n, k, l, b, c, g, h)
    coeff = {}
    for (i, d, *indices), val in determinant().terms():
        if i > degree:
            continue
        v = P(int(val))
        for var, power in zip(values, indices):
            if power:
                v = v*var**power
        coeff[i, d] = coeff.get((i, d), P.zero)+v
    assert max(d for _, d in coeff) == 6

    def conv(x, y):
        return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(degree+1)]

    # Coefficient of p^i in K(p,T) or its W derivative, in the exact ring P.
    def equation(T, i, deriv):
        power = [P.one]+[P.zero]*degree
        z = P.zero
        for d in range(deriv, 7):
            z += sum(coeff.get((k, d), P.zero)*power[i-k]
                     for k in range(i+1))*(d if deriv else 1)
            power = conv(power, T)
        return z

    T = [w]+[P.zero]*degree
    slope = sum(d*(d-1)*coeff.get((0, d), P.zero)*w**(d-2) for d in range(2, 7))
    assert equation(T, 0, 0) == equation(T, 0, 1) == P.zero
    assert slope == -24*c
    pivots = [4*(r**2+7), -6*(r**2-1), -3*(r**3+r**2+13*r+1),
              6*(r**2-1), 3*(r**3+r**2-r-1)]
    answers = [3*e/2-(r**2+1)*A/2, A**2/3+r+1, -2*(r**2+1)*A/9]
    for i, V in enumerate([j, B, e, D, C, None], start=1):
        val = equation(T, i, 0)
        if V is None:
            assert i == 6 and val == (3*r**3+11*r**2+r+1)/3 and val
            print("G163g coefficient 6 = (3r^3+11r^2+r+1)/3 != 0")
            break
        assert val.degree(V) == 1 and val.diff(V) == pivots[i-1] and pivots[i-1]
        value = -val.subs(V, P.zero)/val.diff(V)
        if i <= 3:
            assert value == answers[i-1]
        T = [t.compose(V, value) for t in T]
        coeff = {k: v.compose(V, value) for k, v in coeff.items()}
        assert equation(T, i, 0) == P.zero
        T[i] = -equation(T, i, 1)/slope
        assert equation(T, i, 1) == P.zero
        print("G163g pivot", i, V, "verified")


if __name__ == "__main__":
    verify()
