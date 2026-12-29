"""Exact algebra for G3392--G3402. No quadrature or real-root heuristics."""
from sympy import (Poly, QQ, Rational as Q, binomial, cancel, expand, factor,
                   gcd, symbols)

u, t, l, h, x = symbols("u t l h x")
s = Q(1, 3)
N = 1 - 2*t*u + u**2


def zero(z):
    assert cancel(z) == 0, factor(z)


def coeffs(nu, degree):
    a, b = Poly(0, t, domain=QQ), Poly(1, t, domain=QQ)
    values = [b]
    for j in range(degree):
        a, b = b, (b.mul_ground(2*(j+nu))*Poly(t, t, domain=QQ)
                   - a.mul_ground(j+2*nu-1)).mul_ground(Q(1, j+1))
        values.append(b)
    return values


def moment_check():
    # Compute P_{l+j}^(1/3) / P_{l-1}^(1/3) for j=-4,...,1.
    P = {0: 0, -1: 1}
    for j in range(-1, -4, -1):
        P[j-1] = cancel((2*(l+j+s)*t*P[j] - (l+j+1)*P[j+1])/(l+j+2*s-1))
    P[1] = -(l+2*s-1)/(l+1)
    conv = Poly(N**2, u)
    terms = [sum(conv.nth(j)*P[i-j] for j in range(5)) for i in (0, 1)]
    den = (3*l-10)*(3*l-7)*(3*l-4)
    terms[0] = cancel(terms[0]*den/40)
    terms[1] = cancel(terms[1]*den*(l+1)/(40*(l-10*s)))
    for i in range(1, 4):
        j = l+i
        terms.append(cancel((2*(j-5*s)*t*terms[-1] - j*terms[-2])/(j-10*s)))
    listed = [t*(6*l*t**2-6*l-4*t**2+11),
              3*l*t**2-3*l+3*t**2+4, 7*t,
              -3*l*t**2+3*l+t**2+6, -t*(6*l*t**2-6*l+8*t**2-15)]
    for calc, given in zip(terms, listed):
        zero(calc-given)
    print("G3396 five normalized moments by convolution and recurrence: OK")
    return terms


def symbolic():
    # Independent inverse of z^3 = H^3 + C*H^2 + D*H + E + O(1/H).
    C, D, E, z = symbols("C D E z")
    b = -C/3
    c = -(3*b**2+2*C*b+D)/3
    d = -(6*b*c+b**3+C*(b**2+2*c)+D*b+E)/3
    H = z+b+c/z+d/z**2
    check = expand(H**3+C*H**2+D*H+E-z**3)
    for i in (2, 1, 0):
        zero(check.coeff(z, i))
    HH = expand(H*H.diff(z))
    for i, val in enumerate((1, -C/3, 0, E/3-2*C*D/9+5*C**3/81)):
        zero(HH.coeff(z, 1-i)-val)
    zero(binomial(s, 3)-Q(5, 81))
    print("G3394 inverse coefficients after dividing by N: OK")
    moments = moment_check()
    d0 = -(h*h-2*t*h+1) - l*((4*t*t-2)*h*h-4*t*h+2)/2
    d1 = l*(t*(h*h+1)-2*h)
    a = symbols("a")
    # Put the two roots at a and 1/a, so the test does not reuse root sums.
    r, v = a, 1/a
    A = -(r-h)/(r-v)
    B = -(v-h)/(v-r)
    zero(d0.subs(t, (r+v)/2)-(r-v)**2*(A*B-l*(A**2/r**2+B**2/v**2)/2))
    zero(d1.subs(t, (r+v)/2)-(r-v)**2*l*(A**2/r+B**2/v)/2)
    U = Poly(20*(t*t-1)*(u-h)**3-18*N*(u-h)*(d0+d1*u), u)
    F = (6*l*(t*t-1)*(2*t*h**3-3*h*h+1)
         +(4*t**3-2*t)*h**3+(3-9*t*t)*h*h+6*t*h+t*t-3)
    zero(sum(moments[i]*U.nth(i) for i in range(5))-20*(t*t-1)*F)
    Bx = 4*t**3-2*t+(3-9*t*t)*x+6*t*x*x+(t*t-3)*x**3
    T = (3*x-x**3)/2
    zero(F.subs(h, 1/x)*x**3-Bx-6*l*(1-t*t)*(2*T-2*t))
    zero(Bx.diff(t, 2)-2*(12*t+x**3-9*x))
    zero(Bx.diff(t).subs(t, T)-2*(x*x-1)**3)
    zero(Bx.subs(t, T)-x**3*(1-x*x)**3/4)
    print("G3397 displacement, G3398 cubic, G3402 endpoint identities: OK")


def direct(R):
    # Independent elimination in QQ[t] BEFORE using G3396a or G3398.
    n = 2*R-2
    T = Poly(t, t, domain=QQ)
    P = coeffs(s, n)[-1]
    minus = coeffs(-s, n+1)
    a = minus[-1].mul_ground(n+1)
    b = minus[-2].mul_ground(n-2*s)
    pos = coeffs(2*s, n)
    assert a == (T*pos[-1]-pos[-2]).mul_ground(-2*s)
    assert b == (pos[-1]-T*pos[-2]).mul_ground(-2*s)
    c0 = -a
    d0 = -(a*a-2*T*a*b+b*b)-(R-1)*((4*T*T-2)*a*a-4*T*a*b+2*b*b)
    d1 = (R-1)*(2*T*(a*a+b*b)-4*a*b)
    NCD = [c0*d0, b*d0+c0*d1-2*T*c0*d0,
           b*d1-2*T*(b*d0+c0*d1)+c0*d0, b*d0+c0*d1-2*T*b*d1, b*d1]
    cube = [c0**3, 3*c0*c0*b, 3*c0*b*b, b**3, Poly(0, t, domain=QQ)]
    U = [(20*(T*T-1)*c-18*d).rem(P) for c, d in zip(cube, NCD)]
    prev, cur = Poly(0, t, domain=QQ), Poly(1, t, domain=QQ)
    res = prev
    for j in range(n+5):
        if j >= n:
            res += U[j-n]*cur
        prev, cur = cur, (T*cur.mul_ground(2*(j-5*s))-prev.mul_ground(j)
                          ).mul_ground(1/(j-10*s)).rem(P)
    assert gcd(res, P).degree() == gcd(P, b).degree() == 0
    if R in (3, 5):
        rem = res.rem(P).clear_denoms(convert=True)[1].primitive()[1]
        print(f"R={R} primitive numerator of remainder: {rem.as_expr()}")


def main():
    for R, k, q0, j0 in [(3, 2, 4, 1), (5, 1, 64, 8), (5, 3, 24, 3)]:
        E = (2*R-3)*(3*R-2)-2-R*(1+k*(R-1))
        assert E == q0 == (2*R-2)*j0
    print("G3281 three conditional exceptions: (E,J)=(4,1),(64,8),(24,3)")
    symbolic()
    for R in range(3, 17):
        direct(R)
    print("R=3..16 direct moments coprime to initial gap in QQ[t]: OK")
    print("Integral representation and geometric input are not verified by this script.")


if __name__ == "__main__":
    main()
