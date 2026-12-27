"""Coefficient and support tests, not existence checks for Keller maps."""
from fractions import Fraction as Q
from math import factorial, comb, prod, gcd
from sympy import symbols, expand, resultant, Poly, divisors, Rational

if not __debug__:
    raise RuntimeError("Enable assertions")

count = 0
for n in range(1, 13):
    for d in range(1, 7):
        m = d*n + 2
        N = m+d
        K = n*N+1
        for j in range(1, m):
            for k in (m, N):
                A = K-k
                for c in range(1, n+1):
                    e = c-1
                    # Before taking the finite difference, expand y^h(1-y)^(n-h-1).
                    direct = sum(Q((-1)**(e-h)*comb(n-1, h)*comb(n-h-1, e-h), A-j*h)
                                 for h in range(c))
                    expected = Q(comb(n-1, e)*factorial(e)*j**e,
                                 prod(A-h*j for h in range(c)))
                    assert direct == expected > 0
                    count += 1
print("G2264 positive finite differences", count)

x, y = symbols("x y")
rows = []
for N, n in [(4,1),(5,2),(4,3),(6,1),(7,1),(4,2),(6,2)]:
    K = n*N+1
    J = sum(Rational((-1)**l*comb(n,l),N*l+1)*x**(N*l+1) for l in range(n+1))
    R = Poly(expand(J.subs(x, y)-J), y, x).exquo(Poly(y-x, y, x)).as_expr()
    for k in range(1, K):
        # No need for a K-term Laurent expansion: if D=x^k, a branch
        # multiplier zeta with zeta^k=1 loses exactly N powers.
        norm = Poly(resultant(R, y**k-x**k, y), x)
        assert not norm.is_zero
        expected = (K-1)*k - (gcd(k, K)-1)*N
        assert norm.degree() == expected, (K,k,norm.degree(),expected)
        rows.append(norm.degree())
print("G2266-68 exact resultants", len(rows), "min/max degrees", min(rows), max(rows))

samples = 0
for d in range(1, 31):
    for n in range(1, 41):
        m = d*n+2
        N = m+d
        K = N*n+1
        assert K%2 and K == m*(n+1)-1
        for s in divisors(K)[1:]:
            if s == 3:
                assert n % 3 == 1 and d % 3 == 0
            for delta in sorted({s, 2*s, K-1}):
                if delta >= K:
                    continue
                assert (s-1)*d*(delta-1) >= (d+1)*delta
                for r in (1,2,7):
                    H = delta*(N*r+1)
                    for mu in (m-1,m):
                        assert (s-1)*mu*(H-N) > (K-s)*delta*(N-mu)
                        samples += 1
print("G2268-71 incompatible norm bounds", samples)
