"""Finite tests of G1823. Sieve D(c), then construct and check witnesses."""
from array import array
from bisect import bisect_left
from hashlib import sha256
from math import isqrt
from sympy.ntheory.residue_ntheory import sqrt_mod

LIMIT = 1_000_000

def prime_sieve(n):
    table = bytearray(b"\x01")*(n+1)
    table[:2] = b"\x00\x00"
    for p in range(2, isqrt(n)+1):
        if table[p]:
            table[p*p::p] = b"\x00"*((n-p*p)//p+1)
    return table

def d_rows(limit, primes):
    # Lists of distinct prime divisors up to sqrt(max D), stored by height.
    rootcap = isqrt(2*(limit-1)**2-1)
    head = array("I", [0])*(limit+1)
    factor = array("I", [0])
    link = array("I", [0])
    for p in primes:
        if p > rootcap:
            break
        if p == 2 or pow(2, (p-1)//2, p) != 1:
            continue
        z = int(sqrt_mod(2, p))
        assert z*z%p == 2
        z = z*((p+1)//2)%p
        for start in ((1+z)%p, (1-z)%p):
            for c in range(start, limit+1, p):
                link.append(head[c])
                factor.append(p)
                head[c] = len(link)-1
    for c in range(6, limit+1):
        D = 2*(c-1)**2-1
        x, j = D, head[c]
        ps, ds = [], [1]
        while j:
            p = factor[j]
            j = link[j]
            assert x%p == 0
            ps.append(p)
            old, power = ds[:], 1
            while x%p == 0:
                x //= p
                power *= p
                ds.extend([power*d for d in old])
        if x > 1:
            assert x > rootcap and x*x > D
            ps.append(x)
            ds += [x*d for d in ds]
        yield c, D, ps, ds

def find_witness(g, h, k, Q, nu, primes):
    D, R = g*h, 2*k-g
    v0 = max(1, (h+1)*nu//g)
    found = []
    for v in range(v0, h):
        if v%Q == 0:
            continue
        lo = max(h+1, v*g//nu+1)
        hi = (v*g+k)//nu
        if lo > primes[-1]:
            break
        j = bisect_left(primes, lo)
        while j < len(primes) and primes[j] <= hi:
            P = primes[j]
            if D%P:
                found.append(P)
                if P>R or len(found)==2:
                    return tuple(found)
            j += 1
    raise ArithmeticError((g, h, k, Q, nu, found))

def validate(c, g, Q, nu, witness, table):
    D, k = 2*(c-1)**2-1, 2*c-1
    h, R = D//g, 2*k-g
    assert D==g*h and k<g<2*k
    assert table[Q] and h%Q == 0
    assert nu>0 and D%nu==0 and (nu==R or 2*nu<=R)
    assert 1 <= len(witness) <= 2 and len(witness)==len(set(witness))
    prod = 1
    for P in witness:
        assert table[P] and P>h and D%P
        j = P*nu
        assert j<D and 1<=j%g<=k and (j//g)%Q
        prod *= P
    assert prod > R

def solve(limit=LIMIT, emit=None):
    table = prime_sieve(8*limit+100)
    primes = [p for p in range(len(table)) if table[p]]
    digest = sha256()
    heights = polygons = tests = two = largest = 0
    for c, D, ps, ds in d_rows(limit, primes):
        k = 2*c-1
        candidates = sorted(d for d in ds if k<d<2*k)
        if not candidates:
            continue
        heights += 1
        for g in candidates:
            polygons += 1
            h, R = D//g, 2*k-g
            for Q in sorted(p for p in ps if h%p==0):
                for nu in sorted(d for d in ds if 2*d<=R or d==R):
                    w = find_witness(g, h, k, Q, nu, primes)
                    validate(c, g, Q, nu, w, table)
                    largest = max(largest, max(w))
                    row = (c, g, Q, nu, *w)
                    digest.update((" ".join(map(str, row))+"\n").encode("ascii"))
                    if emit is not None:
                        emit(row)
                    if c==38:
                        print("witness", *row)
                    tests += 1
                    two += (len(w)==2)
    print("range 6..", limit, "heights with a polygon", heights, "polygons", polygons)
    print("tests", tests, "two primes", two, "largest prime", largest)
    print("ordered witnesses sha256", digest.hexdigest())
    return heights, polygons, tests, digest.hexdigest()

if __name__ == "__main__":
    solve()
