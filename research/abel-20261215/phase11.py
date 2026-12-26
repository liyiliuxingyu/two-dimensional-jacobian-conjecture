"""B6-34--40. Weighted rooted trees, independent inversion and sample exponents.
Exact integer and rational checks only, no topological coverage assertion.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, gcd, lcm
from hashlib import sha256


@lru_cache(None)
def alternating(p, v, w):
    # exp(-H B) via f' = -H B' f.
    a, H = p+v, (p+v)*w-1
    f = [Q(1)]
    for k in range(1, w+1):
        f.append(-Q(H, a*k) * sum(comb(a*j, p*j)*f[k-j] for j in range(1, k+1)))
    answer = -f[-1]/H
    assert answer.denominator == 1 and answer > 0
    return int(answer)


def trees(p, v, count):
    k = min(p, v)
    # A half-tree with a distinguished incoming edge of weight i, not
    # included as a vertex. A forest at the root is an ordered list.
    @lru_cache(None)
    def half(black, i, n):
        if n <= 0:
            return 0
        if ((v*n-i if black else p*n-i) % (p+v)) != 0:
            # For a black root v*B - p*W = i, and conversely.
            return 0
        return forest(not black, (v if black else p)-i, n-1)

    @lru_cache(None)
    def forest(black, total, n):
        if total <= 0 or n <= 0:
            return int(total == 0 and n == 0)
        return sum(half(black, j, m)*forest(black, total-j, n-m)
                   for j in range(1, min(k, total)+1) for m in range(1, n+1))

    ans = []
    for w in range(1, count+1):
        n = (p+v)*w
        ans.append(sum(half(True, j, h)*half(False, j, n-h)
                       for j in range(1, k+1) for h in range(1, n)))
    return ans


def check_binomial(p, v, ans):
    for w in range(1, len(ans)+1):
        # Coefficient of x^w in F(x)^((p+v)w) by integer convolution.
        f = [1]+ans[:w]
        g = [1]+[0]*w
        for _ in range((p+v)*w):
            g = [sum(f[i]*g[h-i] for i in range(h+1)) for h in range(w+1)]
        assert g[w] == comb((p+v)*w, p*w)


def family(counts, K, a, ell, chain):
    assert K % lcm(*counts) == 0
    assert gcd(K, ell) == 1 and a+ell < K
    D = 6*K
    # U = -omega^ell. Record slope and intercept by their exponents.
    lines = {((-(a+ell)*j) % K, (-a*j) % K) for j in range(K)}
    assert len(lines) == K
    assert len({(b-c) % K for c, b in lines}) == K
    # Relative to the common marker. The final exponent separates all
    # conjugates and the nonzero root data form a nested chain.
    prev = ()
    for j, w in enumerate(chain):
        n = D*w
        powers = [(D-a-ell)*w, (D-a)*w]+[n-w//h for h in chain[:j+1]]
        assert w % chain[j-1] == 0 if j else w == 1
        assert sorted(set(powers)) == powers and powers[-1] == n-1
        assert 5*K*w < powers[0] < powers[1]
        assert lcm(6, *(Q(i, n).denominator for i in powers)) == n
        if j:
            assert w > chain[j-1]
            assert tuple(Q(i, n) for i in powers[:-1]) == prev
        prev = tuple(Q(i, n) for i in powers)
        # No reliance on numerical values of roots of unity.
        assert gcd(powers[-1], K*w) == 1
        for m in counts:
            v = K//m
            p = a-v
            assert p >= 2 and v >= 2 and gcd(p, v) == 1
            assert min(v, p) <= ell
            u, N = v*w, n-v*w
            assert powers[1] == N-p*w and powers[1] < N < powers[2]
            assert a-1 > v
            b_max = min(p, v)*w-1
            assert min(ell, a)*w+1-b_max >= 2
            assert (v+p)*w == a*w and u == v*w
            # The large centre rescaling gives a common weight.
            for i in chain[:j+1]:
                assert Q(p*w+u-w//i, w) == a-Q(1, i)
    return [sum(s*alternating(a-K//m, K//m, w) for m, s in counts.items())
            for w in chain]


def summarize(values):
    for v in values:
        # Fixed hexadecimal encoding avoids the decimal digit cap.
        b = v.to_bytes((v.bit_length()+7)//8, "big")
        print("bits", v.bit_length(), "sha256(unsigned big endian)", sha256(b).hexdigest())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    cases = 0
    for p in range(2, 11):
        for v in range(2, 11):
            if gcd(p, v) != 1:
                continue
            samples = trees(p, v, 8)
            check_binomial(p, v, samples)
            assert samples == [alternating(p, v, w) for w in range(1, 9)]
            assert samples[0]*(p+v) == comb(p+v, p)
            if p == 2 and v == 3:
                for w in range(1, 9):
                    assert samples[w-1]*w*(w+1) == (5*w-1)*comb(2*w-2, w-1)
            if (p, v) in ((2, 3), (3, 4), (2, 5), (8, 3)):
                print("p v", p, v, "R[1..8]", samples)
            cases += 1
    print("Ordered coprime exponent pairs tested:", cases)
    print("m=2,3 example:", family({2:704, 3:84}, 18, 11, 5, (1, 2, 6)))
    seeds = {2:704, 3:84, 5:85, 7:84, 9:108, 13:169}
    assert sum(seeds.values()) == 1234
    print("Six degrees, K=8190, a=4097, ell=2731, w=1,2,6")
    summarize(family(seeds, 8190, 4097, 2731, (1, 2, 6)))
