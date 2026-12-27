"""G454-459. Compare the divisibility test with independent weighted degrees."""
from collections import Counter
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def by_degrees(e, r, n):
    # Enumerate the weights via the possible orders of the nonzero
    # transverse monomials, using the total degree in (456d).
    result = set()
    for b in range(1, e+1):
        if e % b:
            continue
        E = e//b
        for p in range(1, E):
            q = E-p
            for x, y in ((0, 1), (1, 0)):
                # m*r = p*a + x, m*n = q*a + y.
                if n*p == r*q:
                    continue
                a, rem = divmod(r*y-n*x, n*p-r*q)
                if rem or a <= 0 or gcd(a, b) != 1:
                    continue
                m, rem = divmod(p*a+x, r)
                if rem or m*n != q*a+y:
                    continue
                result.add(m)
    return result


def table5(a):
    ans = set()
    if a % 2:
        ans.add((2, a, (3*a+1)//2))
        ans.add((2, (a+1)//2, 2*a))
    if (2*a+1) % 3 == 0:
        ans.add((3, (2*a+1)//3, a))
    if (a+1) % 4 == 0:
        ans.add((4, (a+1)//4, a))
    return ans


def profiles():
    size = hits = noncoprime = old = ties = 0
    extremes = {}
    multi = []
    for e in range(2, 41):
        prime = all(e % i for i in range(2, e))
        for r in range(2, 35):
            for n in range(r+1, 56):
                if n % r == 0:
                    continue
                size += 1
                degrees = by_degrees(e, r, n)
                fast = set()
                for m in range(1, e+1):
                    d = m*(r+n)-1
                    if e*r % d == 0 or e*n % d == 0:
                        fast.add(m)
                        a, b = d//gcd(d, e), e//gcd(d, e)
                        assert gcd(a, m) == gcd(a, b) == 1
                        assert m < e//b
                        if e == 5 and m > 1:
                            assert (m, r, n) in table5(a)
                        noncoprime += gcd(r, n) > 1
                    elif gcd(r, n) == 1 and e*r*n % d == 0:
                        old += 1
                assert fast == degrees
                hits += len(fast)
                if e <= 5:
                    allowed = {2: {1}, 3: {1, 2}, 4: {1, 3}, 5: {1, 2, 3, 4}}
                    assert fast <= allowed[e]
                if len(fast) > 1:
                    assert e > r+n and not prime
                    ties += 1
                    extremes[e] = max(extremes.get(e, 0), r+n)
                    multi.append((e, r, n, sorted(fast)))
    assert multi[0] == (6, 2, 3, [1, 2])
    print("G456/G457 profiles, passes, noncoprime (r,n) passes:", size, hits, noncoprime)
    print("G456 excluded integral single-pair degrees:", old)
    print("G457 mixed profiles, first:", ties, multi[0])
    print("Maximum mixed r+n in the box by e:", sorted(extremes.items()))


def later_terms():
    # d_1 is the first gcd. A later d_(i-1) could only reduce the upper bound for a.
    counts = Counter()
    first = None
    for e in range(2, 15):
        for r in range(2, 29):
            for n in range(r+1, 41):
                d = gcd(r, n)
                if d == 1 or d == r:
                    continue
                for nstar in range(n+1, 61):
                    if not nstar % d:
                        continue
                    for m in range(1, 11):
                        D = m*(r+nstar)-1
                        v = gcd(D, e)
                        a, b = D//v, e//v
                        if a > m*d:
                            continue
                        delta = b*m*(nstar-n)
                        if delta*r < r+n-d:
                            continue
                        assert e >= 6
                        counts[e] += 1
                        first = first or (e, r, n, nstar, m, a, b)
    print("G458/G459 candidates by e (upper count):", sorted(counts.items()))
    print("First surviving tuple (e, r, n1, n*, m, a, b):", first)


if __name__ == "__main__":
    profiles()
    later_terms()
