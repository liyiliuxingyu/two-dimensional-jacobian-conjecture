"""G1198--1199. Compare j=4,5 directly from the binomial first variations."""
from sympy import symbols, factor, cancel, prod

x, L, Lp, xp, v, a, m, B = symbols("x L Lp xp v a m B")
U = B*(B-1)*(v-a)/2
V = (B-2)*(B-1)*(-3*B*a*x+B*v*x-4*L*xp-4*Lp*x)/6


def C(j):
    return prod((j-1-i*B)/(i+1) for i in range(j))


def first(j):
    z = (j-1)/B
    return cancel(sum(z*prod(z-i for i in range(1, j-l+1))*(B*x)**(j-l)*r
                      / prod(range(1, j-l+1))
                      for l, r in [(2, U), (3, V)] if l <= j)/C(j))


assert cancel(first(2)-(a-v)) == 0
assert cancel(first(3)+v*x+2*(Lp*x+L*xp)/B) == 0
for j in (4, 5):
    w = first(j-2)
    nu = (B+j-3)/2
    rhs = x**2*w-x**(j-2)*v - (
        Lp*x**(j-2)+L*(j-2)*x**(j-3)*xp+w*x**2)/nu + x**2*m/L
    z = cancel((first(j)-rhs)/x**(j-3))
    A = factor(z.diff(xp)/L)
    C0 = factor(z.diff(v)/x)
    eta = factor((z-A*L*xp-C0*x*v+x**(5-j)*m/L)/x)
    assert eta.free_symbols <= {B, Lp, a}
    assert cancel(z-A*L*xp-C0*v*x-eta*x+x**(5-j)*m/L) == 0
    if j == 4:
        assert cancel(A/C0-2*(2*B**2-5*B+8)/(B*(2*B**2-8*B+5))) == 0
    else:
        assert cancel(C0-(B**2-7*B+2)/((B+2)*(3*B-4))) == 0
        assert cancel(A-2*(7*B**2-16*B+20)/(B*(B+2)*(3*B-4))) == 0
    print("j =", j, "A =", A, "C =", C0)
    print("eta =", eta)
print("All residuals zero.")
