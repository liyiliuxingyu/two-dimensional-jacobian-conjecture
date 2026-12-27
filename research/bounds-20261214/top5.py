"""A23, A23a. Symbolic rational identities, limits and small polynomial models.

The checks do not certify the contact tree arguments or the global conjecture.
"""
from fractions import Fraction as Q
from math import gcd
import sympy as sp


if not __debug__:
    raise RuntimeError("Assertions are required")


def zero(expr):
    assert sp.cancel(expr) == 0, expr


def check_identities():
    x, r, s, v, m, b, d, T, c, j, h, p, D, A, a = sp.symbols(
        "x r s v M b d T c j h p D A a", positive=True)

    def L(t, k):
        return t / (t + r - r/k)

    # Parent label c, child label j; absolute change of the contact weight.
    delta = sp.solve(sp.Eq(T*c/r-(s-1)*x, (T+s*x)*j/r), x)[0]
    ratio = (T+s*delta)*j/(T*c)
    zero(ratio - L(j, s)/L(c, s))
    # A product inequality for every real s >= 2, d > b > 0.
    zero(sp.diff(L(d, s)/L(b, s), s)
         - r*d*(d-b)/(b*(s*d+s*r-r)**2))
    zero(sp.diff(L(x, m)/L(x, 2), x)
         - (r/2-r/m)/(x+r-r/m)**2)
    zero(sp.diff(x*(x+A)/(x+a)**2, x) - ((2*a-A)*x+a*A)/(x+a)**3)
    zero(-T*p-D*h + h*(T+D) + T*(p-h))  # pole coefficient
    # U and V in the text. Their ratio factors through L_2^2/L_M.
    U = L(d, m)*L(b, 2)/L(d, 2)
    V = L(b, m)*L(d, 2)/L(b, 2)
    zero(V/U - (L(d, 2)**2/L(d, m))/(L(b, 2)**2/L(b, m)))
    lower = sp.cancel((1-U)/(1-V))
    zero(sp.limit(lower, d, b, dir="+") - 1)
    zero(sp.limit(lower, d, sp.oo)
         - (a*(b+A)/((b+a)*(A-a))).subs({a: r/2, A: r-r/m}))
    at_two = sp.cancel(lower.subs(m, 2))
    zero(at_two - (d+r/2)/(b+r/2))
    assert sp.limit(at_two, d, sp.oo) == sp.oo
    print("A23: rational recurrences, comparisons and both endpoint limits passed")


def check_grid():
    count = 0
    for r in range(2, 11):
        for m in range(1, 5):
            M = r*m

            def L(t, s):
                return Q(t*s, t*s+r*(s-1))

            for b in range(r+1, 3*r):
                if b % r == 0:
                    continue
                for d in range(b+1, 4*r+1):
                    if d % r == 0:
                        continue
                    U = L(d, M)*L(b, 2)/L(d, 2)
                    V = L(b, M)*L(d, 2)/L(b, 2)
                    assert 0 < U < V < 1 and (1-U)/(1-V) > 1
                    for s in range(2, M+1):
                        assert L(d, M)*L(b, s)/L(d, s) <= U
                        assert L(b, M)*L(d, s)/L(b, s) >= V
                    count += 1
    print("A23:", count, "strict rational gap checks")


def model(M, C, a, n, ell=1):
    # Only the subfamily u=1 in A23a. Here P_0=1+X.
    S = M+C-1
    assert S % a == 0 and gcd(a, n) == 1
    k = S//a
    e = n*k
    assert M-a in (0, 1) and C-a*(k-1) in (0, 1)
    z, y = sp.symbols("z y")
    X = z**n/y**a
    beta = sp.Rational(C, M)
    f = sp.expand(y**M*(1+X))
    g = sp.expand(y**C*sum(sp.binomial(beta, i)*X**i for i in range(k)))
    B = sp.binomial(beta, k)
    assert B != 0 and gcd(M, C) % ell == 0 and gcd(ell, e) == 1
    assert (n+a*e) % ell == 0
    for F in (f, g):
        assert all((i-e*j) % ell == 0 for i, j in sp.Poly(F, z, y).monoms())
    jac = f.diff(z)*g.diff(y) - f.diff(y)*g.diff(z)
    zero(jac - e*M*B*z**(e-1))
    shift = -f.coeff(y, M-1)/M
    ff, gg = [sp.expand(F.subs(y, y+shift)) for F in (f, g)]
    assert ff.coeff(y, M-1) == 0
    zero(ff.diff(z)*gg.diff(y)-ff.diff(y)*gg.diff(z) - jac)
    print("A23a: (M,C,e,ell) =", (M, C, e, ell), "B =", B)


if __name__ == "__main__":
    check_identities()
    check_grid()
    model(2, 3, 2, 1)
    model(3, 4, 2, 1)
    model(4, 6, 3, 1, 2)
    model(2, 3, 1, 1)
    model(4, 6, 3, 5, 2)
