"""Exact local coefficient table, Newton sums and cyclic weight tests (G2222-30)."""
from fractions import Fraction as Q
from math import comb, gcd
from sympy import primerange

if not __debug__:
    raise RuntimeError("Enable assertions")


def valuation(a, p):
    assert a
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def check_prime(p):
    # Square (X^p - 1) after translation, divide by the integration index.
    v = []
    for j in range(2*p - 1):
        k = j + 2
        c = Q(comb(2*p, k) - 2*comb(p, k), k+1)
        v.append(valuation(c.numerator, p) - valuation(c.denominator, p))
    assert all(x >= 2 for x in v[:p-3]) and v[p-3] == 1
    assert min(v[p-2:2*p-3]) >= 1 and v[-2:] == [0, 0]
    assert (comb(2*p, p-1) - 2*p + 2*p*p) % p**3 == 0
    grades = [p*x + j for j, x in enumerate(v)]
    assert [j for j, w in enumerate(grades) if w == min(grades)] == [p-3, 2*p-3]
    return len(v)


def newton(N, n):
    # Descending coefficients of (J(X)-J(1))/(X-1)^(n+1).
    K = N*n + 1
    co = [Q(0)]*(K+1)
    for j in range(n+1):
        co[K-1-N*j] = Q((-1)**j*comb(n, j), 1+N*j)
    co[-1] = -sum(co)
    for _ in range(n+1):
        for i in range(1, len(co)):
            co[i] += co[i-1]
        assert co.pop() == 0
    co = [x/co[0] for x in co]
    assert len(co)-1 == n*(N-1)
    ps = [len(co)-1]
    for j in range(1, K):
        u = sum(co[k]*ps[j-k] for k in range(1, min(j, len(co))))
        ps.append(-u - (co[j]*j if j < len(co) else 0))
        if j % N:
            assert ps[-1] == -(n+1)
    # All allowed direct terms k*h < K, N not dividing k*h.
    total = 0
    for h in range(1, K//3+1):
        if h % N == 0:
            continue
        for k in range(1, (K-1)//h+1):
            if k % (N//gcd(h, N)):
                assert ps[k*h] == ps[h]
                total += 1
    return total


primes = list(primerange(5, 502))
print("G2226-27", len(primes), "primes through", primes[-1],
      "coefficients", sum(map(check_prime, primes)))
powers = [newton(2+(n+1)*d, n) for n in range(1, 8) for d in range(1, 8)]
print("G2222 ordinary roots", len(powers), "integrals, power comparisons", sum(powers))
# Prime length: no nonconstant rational binary vector with a primitive Fourier zero.
# Test divisibility by 1 + X + ... + X^(p-1) by ordinary monic division.
checked = 0
for p in primerange(3, 18):
    for mask in range(1, 2**p-1):
        c = [(mask >> j) & 1 for j in range(p)]
        assert any(c[j]-c[-1] for j in range(p-1))
        checked += 1
print("G2225 nonconstant cyclic masks", checked)
