"""Cross-check the Wronskian calculation and integer bounds in G1788–1795."""
from math import gcd

import sympy as sp

x, z, p, q = sp.symbols("x z p q")
P, Q, phi, g = [sp.Function(s)(x) for s in ("P", "Q", "phi", "g")]
dx = lambda a: sp.diff(a, x)
B = dx(P)*phi+q*P*g
T = dx(Q)*phi+p*Q*g
K = p*dx(P)*Q-q*P*dx(Q)
assert sp.expand(p*Q*B-q*P*T-K*phi) == 0
assert sp.expand(dx(P)*T-dx(Q)*B-K*g) == 0
j1 = p*dx(B)*Q+(p-1)*dx(P)*T-(q-1)*B*dx(Q)-q*P*dx(T)
assert sp.expand(j1-dx(K)*phi-K*(dx(phi)+(p+q-1)*g)) == 0
print("inverse matrix, linearized Jacobian and derivative of K: exact identities")

# General nonintegral example. The operator applied to the polynomial part
# cancels the nonnegative terms of the operator applied to its remainder.
k, S = 13, 11
D = 4*k
A = x**D+x**(D-2)-3*x**(D-8)+2
M = (S-1)*k
delta = sp.Rational(S-1, 4)
acc = [sp.Integer(1)]
for n in range(1, (M+D)//2+1):
    acc.append(sum(((delta+1)*j-n)*a*acc[n-j]
                   for j, a in [(1, 1), (4, -3), (D//2, 2)] if j <= n)/n)
F = sum(c*x**(M-2*j) for j, c in enumerate(acc) if 2*j <= M)
E = sum(c*x**(M-2*j) for j, c in enumerate(acc) if 2*j > M)
L = lambda h: sp.expand(dx(A)*h-A*dx(h)/delta)
assert sp.degree(L(F), x) <= D-3
assert all(h.as_powers_dict().get(x, 0) < 0 for h in sp.Add.make_args(L(F+E)))
print("nonintegral truncation in Q((1/x)): checked through x^0, degree", sp.degree(L(F), x))

counts = {4: 0, 5: 0}
for c in range(6, 3001):
    B = 2*c
    S = B-3
    for q in (4, 5):
        p = S-q
        if p <= q or gcd(p, q) != 1:
            continue
        assert ((p-1) % q == 0) == (c % 2 == 0 if q == 4 else c % 5 == 2)
        if (p-1) % q:
            continue
        amax = B*((S-1)*q+p)//(2*S-1)-2
        assert 2*B <= amax < 3*B
        for ell in range(1, q-1, 2):
            hi = amax//B if ell == 1 else q-1
            assert hi == ell+1
            assert hi*((B-1)*(S-1)-2) < hi*B*(S-1)
        counts[q] += 1
print("admissible coprime congruence inputs, 6 <= c <= 3000:", counts)
print("No values in this test are asserted to come from a Keller pair.")
