"""Recheck the integer reductions and exact scaled Wronskians in G1796–1808."""
from math import gcd
import sympy as sp

Y, r, c, z, t = sp.symbols("Y r c z t")
B = 2*c
k = B-1
tau = 1+c*r
d = 2*tau-r
q = 2*d
p = (c-3)*d-tau
S = p+q
J = B-3
l = k*(c-3)-c
eqs = [k*tau-c*d+1, k*p-1-l*d, k*S-1-(l+2*k)*d, d*J-r-2*S,
       2*k+l-2*(c-1)**2+1, S-J*tau+(c-1)*r]
assert all(sp.expand(a) == 0 for a in eqs)
print("six exact identities in Z[c,r]")
p, q, h = sp.symbols("p q h")
P, Q, phi, g = [sp.Function(a)(Y) for a in ("P", "Q", "phi", "g")]
der = lambda a: sp.diff(a, Y)
K = p*der(P)*Q-q*P*der(Q)
D = der(P)*phi+q*P*g
T = der(Q)*phi+p*Q*g
expr = p*der(D)*Q+(p-h)*der(P)*T-(q-h)*D*der(Q)-q*P*der(T)
assert sp.expand(expr-der(K)*phi-K*(der(phi)+(p+q-h)*g)) == 0
print("order-h linearization with variable h: exact")
m, l, k, d = sp.symbols("m l k d")
A, B1 = sp.Function("A")(t), sp.Function("B")(t)
J = p*(k*q*A-d*t*A.diff(t))*B1-q*A*(k*p*B1-d*t*B1.diff(t))
assert sp.expand(J-d*t*(q*A*B1.diff(t)-p*A.diff(t)*B1)) == 0
print("reciprocal polynomial Wronskian: exact")
cases = layers = 0
for c in range(6, 106):
    k, B, J = 2*c-1, 2*c, 2*c-3
    for r in range(1, 33):
        tau = 1+c*r
        d = 2*tau-r
        p, q = (c-3)*d-tau, 2*d
        assert (gcd(p, q) == 1) == (r % 2 == 0)
        if gcd(p, q) != 1:
            continue
        cases += 1
        S = p+q
        assert k*(d-tau)%d == 1 and 2*(d-tau)>tau
        assert p%q == (d-tau if c%2 == 0 else 2*d-tau)
        vmax = B*((J-1)*q+p)//(2*J-1)-2
        assert 2*vmax < 5*B*tau
        for v in range((tau+1)//2):
            i = 2*tau+v
            for j in set((0, v//r)):
                n = c*i+j
                if 2*n>vmax:
                    continue
                b, g = divmod(n*d, tau)
                assert g==v-j*r and b == 2*n+2-i
                assert b >= B*d and b>k*i and b<k*q
                assert b>k*tau+1 and 0 <= 2*g<tau
                assert i<=q-1
                H = g if g else tau
                M = k*(S-H)
                lost = (H-g)//tau
                assert (M+b-2-lost)//d-M//d >= k
                assert (M-(1-b+lost))%d == 0
                layers += 1
print("c=6..105, r=1..32, coprime pairs:", cases)
print("endpoint checks at first/last permitted j for each tested v:", layers)
