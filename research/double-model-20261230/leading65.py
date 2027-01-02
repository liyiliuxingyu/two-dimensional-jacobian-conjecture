"""Exact leading equations in G3842--G3845. No numeric root finding."""
import sympy as s

u, t = s.symbols("u t")
P = 1 + 2*u*t + t**2
for a, K, q in [(1, 2, 3), (1, 3, 5), (2, 2, 3), (3, 3, 5),
                (1, 5, 3), (2, 4, 7), (2, 6, 3), (1, 8, 5)]:
    e = K - 1
    N = (2*a + 1)*e + 1
    p = (q*(2*a + 1) - 1)*e//2
    assert e % q != 0 and q % 2 == 1 and q > 1
    alpha = s.Rational(p, q)
    C = [s.Integer(1), 2*alpha*u]
    for j in range(1, N):
        C.append(s.expand((2*(alpha-j)*u*C[j] + (2*alpha-j+1)*C[j-1])/(j+1)))
    for j, cj in enumerate(C):
        assert s.expand((1-u**2)*cj.diff(u, 2) + (2*alpha-1)*u*cj.diff(u)
                        + j*(j-2*alpha)*cj) == 0
    A = s.Poly(C[N], u, domain=s.QQ)
    assert A.degree() == N and A.gcd(A.diff()).degree() == 0
    assert A.eval(1) == s.binomial(2*alpha, N) != 0
    assert A.eval(-1) == (-1)**N*A.eval(1)
    assert all(A.nth(i) == 0 for i in range((N+1) % 2, N, 2))
    assert A.gcd(s.Poly(C[N-1], u, domain=s.QQ)).degree() == 0
    Y = sum(c*t**j for j, c in enumerate(C[:-1]))
    r = P*Y.diff(t) - alpha*P.diff(t)*Y
    assert s.expand(r + N*C[N]*t**(N-1) - (N-1-2*alpha)*C[N-1]*t**N) == 0
    print(f"a={a} K={K} q={q} p1={p} N={N} ratios={N//2} simple=yes")
    if N <= 7:
        print("  primitive:", A.clear_denoms(convert=True)[1].primitive()[1].as_expr())
print("rational coefficient identities: PASS")
