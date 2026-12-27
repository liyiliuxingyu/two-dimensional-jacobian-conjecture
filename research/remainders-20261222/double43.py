"""G1566-1568.  Use the log derivative, independently of the binomial sum."""
from sympy import Poly, Rational, binomial, expand, factor, symbols


def count(d):
    j = 0
    while 2*d - 5*j > 2:
        j += 1
    return 2 + 2*j


assert [d for d in range(1, 7) if count(d) <= d] == [6]
assert [d for d in range(3, 8) if count(d) <= d] == [6]
print("d=1..7, required directional multiplicities:", [count(i) for i in range(1, 8)])
a, d, w, u = symbols("a d w u")
H = w**2 * (w**2 + a)**2 + d*(w**2+a)
h = Poly(expand(u**6 * H.subs(w, 1/u)), u)
assert h.nth(0) == 1
# y = (u^6 H(1/u))^(7/2), hence 2h y' = 7 h' y.
y = [1]
for n in range(1, 25):
    y.append(expand(sum((9*j-2*n)*h.nth(j)*y[n-j]
                        for j in range(1, min(6, n)+1)) * Rational(1, 2*n)))
assert all(y[i] == 0 for i in range(1, 25, 2))
C = [binomial(Rational(7, 2), j) for j in range(7)]
assert expand(y[22] - C[4]*d**4*(a**3-a*d/5)) == 0
assert expand(y[24] - C[5]*d**5*(a**2-d/4)) == 0
print("w^-1", factor(y[22]))
print("w^-3", factor(y[24]))
f = 5*a**3-a*d
g = 4*a**2-d
assert expand(16*a*f-(20*a**2+d)*g) == d**2
print("16a f - (20a^2+d)g = d^2, inconsistent with d nonzero")
