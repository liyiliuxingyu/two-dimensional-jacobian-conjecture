"""Bounded part of the proof of nonsingularity of the matrix (2533).

No sampling.  First try a prime divisor of one of the second denominators.
We retain every pair for which this divisor could possibly cancel.
"""
from collections import Counter
from math import isqrt
from pathlib import Path
import sys
import numpy as np
from sympy import primerange, isprime, primitive_root

if not __debug__:
    raise RuntimeError("enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'affine-sections-20261227'))
from fourier53 import test


def primes(n):
    prime = bytearray(b"\1")*n
    prime[:2] = b"\0\0"
    for d in range(2, isqrt(n-1)+1):
        if prime[d]:
            prime[d*d::d] = b"\0"*len(prime[d*d::d])
    return [j for j, b in enumerate(prime) if b]


def small(table):
    # All factors used to compute the rational matrix are invertible mod L.
    L = 4294967291
    assert isprime(L) and 251**3*160+1 < L
    count = 0
    for p in table:
        if not 5 <= p <= 251:
            continue
        g = int(primitive_root(p))
        powers = [pow(g, j, p) for j in range(p-1)]
        assert sorted(powers) == list(range(1,p))
        for q in table:
            if q >= p*(160 if p < 11 else 20):
                break
            if q >= 3 and q != p:
                assert test(p,q,powers,L), (p,q)
                count += 1
    print("small direct modular gcd", count, "prime", L, flush=True)


def inverse_vector(q, p):
    # Fermat, checked by multiplication for every entry.
    a, t, n = q % p, np.ones_like(q), p-2
    while n:
        if n % 2:
            t = t*a % p
        a = a*a % p
        n //= 2
    assert np.all(q*t % p == 1)
    return t


def escape(p, q, b, ell):
    # ell is prime in (p,2p), q is a vector of primes in [3,4p) excluding p.
    # q*b*ell = 1 mod p. v=b*ell must be present with nonzero index.
    v = b*ell
    qb = q*b
    assert np.all((qb*ell) % p == 1)
    skip = (v >= p*p) | (q == ell) | ((q*v) % (p*p) == 1)
    # u=a*ell < p*q.  Keep even a few extra cases: a<q suffices to
    # enumerate, and the congruence mod q plus the sign test is necessary.
    t = (qb % ell)*pow(p,-1,ell) % ell
    for sign in (1,-1):
        a = sign*t % ell
        for j in range(4):
            x = a + j*ell
            skip |= (x < q) & ((p*ell*x) % q == 1)
    return skip


def scalar(p, q, ell):
    """Independent divisibility search in both full progressions."""
    K = p*p*q
    chosen = [k for k in range(p*pow(p,-1,q), K, p*q) if k % (p*p)]
    assert len(chosen) == p-1
    left = [k//ell for k in chosen if k % ell == 0]
    right = [(K+1-k)//ell for k in chosen if (K+1-k) % ell == 0]
    assert len(left) <= 1 and len(right) <= 1
    return bool(right) and (not left or
        (left[0]-right[0]) % ell != 0 and (left[0]+right[0]) % ell != 0)


def large(table):
    hist = Counter()
    cross = count = rows = 0
    vector = np.array(table, dtype=np.int64)
    for i, p in enumerate(table):
        if p < 257:
            continue
        if p >= 65536:
            break
        q = vector[1:np.searchsorted(vector,4*p)]
        q = q[q != p]
        assert q.dtype == np.int64
        count += len(q)
        rows += 1
        inv = inverse_vector(q,p)
        for j, ell in enumerate(table[i+1:i+65], 1):
            assert p < ell < 2*p
            b = inv*pow(ell,-1,p) % p
            keep = escape(p,q,b,ell)
            if p <= 401 or (p % 1009 == 1 and j == 1):
                for u in (q[~keep] if p <= 401 else q[~keep][:3]):
                    assert scalar(p,int(u),ell)
                    cross += 1
            hist[j] += int((~keep).sum())
            if not keep.any():
                break
            q, inv = q[keep], inv[keep]
        else:
            raise AssertionError((p,q[:10]))
    assert sum(hist.values()) == count
    print("large rows",rows,"pairs",count,"scalar comparisons",cross)
    print("first successful prime index and counts",sorted(hist.items()))
    print("All bounded pairs verified.")


def main():
    tab = primes(4*65536)
    assert tab == list(primerange(4*65536))
    small(tab)
    large(tab)


if __name__ == "__main__":
    main()
