"""A10 finite checks for the smallest four-level input.

The code checks the scaled expansion through S+2l, the moment matrix
and the nonsingular constant system. It does not compute full germs.
"""
from math import comb
import sympy as sp

if not __debug__:
    raise RuntimeError("Assertions are required")

Q = sp.Rational
a, n, l, h = 153, 7, 16, 84
S = 14*(a+n)+8*l
c = 16*a+1
assert (n, l, h) == (Q(a+1, 22), Q(a+n, 10), (a+n+Q(l, 2))/2)
assert S+2*l == 15*(a+n) and S+2*l+7*n == c
assert 2*h > 7*l
x, U, C, E, B, H, K, D = sp.symbols("x U C E B H K D")
# C, E and B here are unexpanded polynomials of degree at most one in x.
out = {}
for p, weight, coeff in ((Q(3, 2), 12*(a+n), H), (Q(7, 4), 14*(a+n), K),
                         (Q(15, 8), 15*(a+n), D)):
    for i in range((S+2*l-weight)//(3*l+2*h)+1):
        for j in range(i+1):
            for k in range((S+2*l-weight-(3*l+2*h)*i-l*j)//(2*l)+1):
                w = weight+(3*l+2*h)*i+l*j+2*l*k
                power = 4*p-4*i-2*k+i-j
                if power.is_integer and power >= 0:
                    assert 2*power+i+k <= 15
                    continue
                term = (coeff*sp.binomial(p, i)*comb(i, j)*sp.binomial(2*p-2*i, k)
                        *U**power*C**k*E**(i-j)*B**j)
                if term:
                    out[w] = out.get(w, 0)+term

R0 = Q(3, 4)*H*E*B+Q(35, 128)*K*C**4
R1 = Q(3, 8)*H*(B**2-C*E**2)
R2 = -Q(3, 4)*H*E*B*C-Q(7, 256)*K*C**5
assert set(out) == {S, S+l, S+2*l}
assert sp.expand(out[S]-R0/U) == 0
assert sp.expand(out[S+l]-R1/U**2) == 0
assert sp.expand(out[S+2*l]-R2/U**3-D*U**Q(15, 2)) == 0
assert sp.expand(R2+C*R0-Q(63, 256)*K*C**5) == 0

M = sp.Matrix([[comb(i+k-1, k-1) for k in range(1, 8)] for i in range(17, 24)])
assert M.det() == 1
p = 16+Q(1, a)
moments = [(-1)**i*sp.binomial(p, i) for i in range(17, 25)]
d6 = sum((-1)**(6-i)*comb(6, i)*moments[i] for i in range(7))
d7 = sum((-1)**(7-i)*comb(7, i)*moments[i] for i in range(8))
assert d6 != 0 and d7 != 0 and (M.inv()*sp.Matrix(moments[:7]))[6] == d6
b3 = sp.binomial(Q(19, 2), 10)
b4 = -sp.binomial(Q(21, 2), 11)
# At A=1 and beta=+1,-1 choose C(beta)=beta, B(beta)=1/E(beta).
# In each case E(beta)^4=beta. Compute in QQ[E]/(E^4-beta).
constants = {H: 1, K: -Q(96, 35)}
constants[D] = -Q(63, 256)*constants[K]/b3
H4 = -constants[D]*b4/d6
assert H4 and constants[D]*b4*11 != 0
for beta in (1, -1):
    eqs = sp.Matrix([R0, R1, R2+D*b3*beta]).subs(constants)
    det = eqs.jacobian([C, E, B]).det()
    def at(expr):
        return sp.rem(sp.expand(expr.subs({C: beta, B: beta*E**3})), E**4-beta, E)
    assert all(at(f) == 0 for f in eqs)
    assert sp.gcd(at(det), E**4-beta) == 1
    assert sp.gcd(at(B**2+C*E**2), E**4-beta) == 1
degree = 96*a+96*n+48*l+24*h
assert (degree, 1+23*8*a-degree) == (18144, 10009)
print("A10: r=1224 e=24; weights", sorted(out), "last coefficient weight", c)
print("Seven-column determinant", M.det(), "nonzero differences d6,d7; both node Jacobians invertible.")
print("I(f,g) =", degree, "nu =", 1+23*8*a-degree)
