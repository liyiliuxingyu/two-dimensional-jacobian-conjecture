"""Check the coefficient supports of G5156--5164, not polynomial maps."""
from collections import Counter
from math import gcd

count = Counter()


def pairs(a, b, k):
    return {(i, k - i) for i in a if k-i in b}


def check(j, z):
    s = j+z
    mu = 5*j-2
    n, L = 4*s-mu, 3*z+1
    t, theta = n//2, mu//2
    assert s < L < 2*s and n >= L and n % s != 0
    assert s-1 <= 2*z and 0 < theta < 2*s and theta != s
    assert 4*(s-theta)-12*z-3 == 1-6*j-8*z > 3-12*s
    assert 3-12*s < -8*z-5 and s < mu
    rows = {0, s, 2*s, 3*s, 4*s, n}
    a, b = {0, s} | set(range(L, 2*s+1)), {0, s} | set(range(L, 4*s-L+1))
    count["all"] += 1
    if z == j-1:
        count["edge"] += 1
        assert n == L and 2*n == 3*s-1
        for i in range(2*s+1, n+s):
            assert i not in rows and pairs(a, b, i) == {(0, i)}
            b.remove(i)
        assert max(b) == n+s+1
        x = {i for i in a if i <= n}
        assert pairs(x, b, n+1) == {(0, n+1)}
        assert pairs(x, b-{n+1}, n+s+1) == {(0, n+s+1)}
        x = {i for i in a if i <= n+1}
        y = b-{n+s+1}
        assert pairs(x, y, n+1) == {(0, n+1), (n+1, 0)}
        assert pairs(x, y, n+2) == {(0, n+2)}
        assert pairs(x, y-{n+2}, 2*n+2) == {(n+1, n+1)}
        assert rows.isdisjoint({n+1, n+2, n+s+1, 2*n+2})
        b = a.copy()
        stop = 2*s-1
    else:
        count["interior"] += 1
        stop = 2*s
        assert n+s < 2*L and n < L+s
    for i in {n} | set(range(L, stop)):
        assert (i in rows) == (i == n) and i+s not in rows
        assert pairs(a, b, i) == {(u, v) for u, v in
            [(0, i), (i, 0)] if u in a and v in b}
        assert pairs(a, b, i+s) == {(u, v) for u, v in
            [(s, i), (i, s)] if u in a and v in b}
    if n > 2*s:
        assert z >= j
        count["above"] += 1
        return
    if z == j-1:
        assert pairs(a, b, 2*s-1) == {(0, 2*s-1), (2*s-1, 0)}
        u = {0, s, n, 2*s-1, 2*s}
        assert 4*s-2 not in rows and pairs(u, u, 4*s-2) == {(2*s-1, 2*s-1)}
    else:
        for q in range(2*s+1, 4*s-L+1):
            assert q not in rows and pairs(a, b, q) == {(0, q)}
    u = {0, s, n, 2*s}
    assert 2*n not in rows and pairs(u, u, 2*n) == {(n, n)}
    assert n+2*s not in rows and pairs(u, u, n+2*s) == {(n, 2*s), (2*s, n)}
    count["below"] += 1


for j in range(4, 101, 2):
    for z in range(j-1, 2*j-1):
        s, mu = j+z, 5*j-2
        if gcd(s, mu) != 1:
            continue
        check(j, z)
        t = 2*z+1-j//2
        h = gcd(t, 8*s)
        assert h == gcd(t, 8)
        count["gcd"+str(h)] += 1
        if h >= 2:
            d = mu//4
            assert j >= 6 and mu == 4*d and 2*s < 3*t and t > 2
            assert 15-20*s < -4*z and 4-5*j+8*z > 0
        if h >= 4 and z == j-1:
            assert 2*s-4*z-1 == 1 and max(t-4*z-1, 3-18*s, -4*z-1) < -1
            count["four-edge"] += 1
        if h == 8:
            e = 2 if s % 4 == 1 else 0
            L = s-4*z-1
            assert 0 > L-e > max(-2*s, -4*z-1, L-d, 3-19*s)
for k in sorted(count):
    print(k, count[k])
print("Convolution supports and degree comparisons matched.")
