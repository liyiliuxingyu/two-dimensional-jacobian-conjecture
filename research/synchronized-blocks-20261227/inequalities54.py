"""Check elementary endpoints, and recheck prime witnesses without arrays."""
import argparse
from fractions import Fraction as F
from bisect import bisect_left
from collections import Counter
from sympy import primerange


def series(x):
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    L = 2*sum(t**j/j for j in range(1,48,2))
    return L, L + 2*t**49/(49*(1-t*t))


def logrange(n):
    e = n.bit_length()-1
    a, b = series(F(n,2**e))
    u, v = series(F(2))
    return a+e*u, b+e*v


def endpoints():
    for p,k in [(5,160),(11,20),(257,4),(65536,3)]:
        assert (F(26,25)*p+6*logrange(p)[1])/(p-2) < logrange(k)[0]
    p = 2**16
    assert logrange(p)[0] > 11 and 6*logrange(p)[1]/p < F(1,100)
    assert p > 32**3 and p > 128**2 and p**3 > (16*32)**5
    assert F(26,25)*(1+F(1,32)+F(1,128)+F(1,16)) < F(6,5)
    assert logrange(3)[0] > 1 and logrange(6)[1] < F(9,5)
    assert 11*F(8,9)-F(23,90) > F(745,100)
    assert 11*F(2,3)+1-F(23,30) > F(745,100)
    print("G2700--2704 endpoint bounds OK (rational series)")


def independent(p,q,ell):
    # For ell>p, at most one eligible term in each progression.
    if q == ell:
        return False
    v = ell * pow(q*ell, -1, p)
    V = q*v
    if v >= p*p or V % (p*p) == 1:
        return False
    u = ell * pow(p*ell, -1, q)
    if u >= p*q or u % p == 0:
        return True
    U = p*u
    return (U+V) % (ell*ell) != 0 and (U-V) % (ell*ell) != 0


def scalar(full):
    primes = list(primerange(3,4*65536))
    counts = Counter()
    size = 0
    for i,p in enumerate(primes):
        if p < 257 or p >= 65536:
            continue
        r = primes[i+1:i+7]
        assert len(r) == 6 and p < r[0] and r[-1] < 2*p
        bound = bisect_left(primes, 4*p)
        size += bound-1
        indices = range(bound) if full else sorted(set((0,i-1,i+1,bound-1)))
        for j in indices:
            q = primes[j]
            if q == p:
                continue
            for rank,ell in enumerate(r,1):
                if independent(p,q,ell):
                    counts[rank] += 1
                    break
            else:
                raise AssertionError((p,q))
    assert size == 74639453 and (not full or sum(counts.values()) == size)
    print("large rectangle count",size,"scalar witnesses",sum(counts.values()))
    print("rank counts",sorted(counts.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    endpoints()
    scalar(args.full)
