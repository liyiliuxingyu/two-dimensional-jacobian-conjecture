"""G2720.  Exact tests for a period-free set with two prime divisors."""
from collections import Counter
from math import gcd, lcm
from sympy import primerange, factorint
from argparse import ArgumentParser


def cases(n):
    ps = list(primerange(3,n//9+1))
    for i,p in enumerate(ps):
        if p**3 > n:
            break
        for q in ps[i+1:]:
            if p*p*q > n:
                break
            x = p
            while x*q <= n:
                y = q
                while x*y <= n:
                    if x != p or y != q:
                        A = p
                        while A <= x:
                            B = q
                            while B <= y:
                                L = x*y//(A*B)
                                if L > 1:
                                    yield p,q,A,B,L
                                B *= q
                            A *= p
                    y *= q
                x *= p


def independent_cases(n):
    # Count by prime factorizations of all odd indices, not by tuples.
    # Simultaneously record the total number of possible nontrivial splits.
    table = bytearray(n+1)
    exps = [1]*(n+1)
    for p in primerange(3,n+1):
        for k in range(p,n+1,2*p):
            table[k] += 1
            d, u = 1, k
            while u % p == 0:
                u //= p
                d += 1
            exps[k] *= d-1
    return {k:exps[k]-1 for k in range(3,n+1,2)
            if table[k] == 2 and exps[k] > 1}


def solve(p,q,A,B,L):
    K = A*B*L
    start = pow(A,-1,B)
    top = (1+K-A*start)//B
    assert A*start+B*top == 1+K and 0 < top < A*L
    assert top-(L-1)*A > 0

    def first(u,v):
        return gcd(A*u,K) == A and gcd(B*v,K) == B

    def isolated(j,u,v):
        # Both arithmetic progressions have length L.  With ell >= L
        # there is at most one multiple in each, since a step divisible
        # by ell forces the whole progression to be nonzero mod ell.
        for ell in set(factorint(u)) | set(factorint(v)):
            if ell < L:
                continue
            if u % ell == 0:
                if A % ell == 0:
                    return True
                h = (top * pow(A,-1,ell)) % ell
            else:
                if B % ell == 0:
                    return True
                h = (-start * pow(B,-1,ell)) % ell
            if h == j or h >= L:
                return True
        return False

    if L > 300:
        for j in range(L):
            u,v = start+j*B,top-j*A
            if first(u,v) and isolated(j,u,v):
                return "prime",1
    terms = []
    for j in range(L):
        u,v = start+j*B,top-j*A
        assert A*u+B*v == 1+K
        terms.append((u*v,first(u,v)))
    assert any(f for _,f in terms)
    passes = 0
    while terms:
        passes += 1
        left = [1]
        for d,_ in terms:
            left.append(lcm(left[-1],d))
        right = 1
        keep = []
        for j in range(len(terms)-1,-1,-1):
            d,f = terms[j]
            m = d//gcd(d,lcm(right,left[j]))
            if m >= L:
                if f:
                    return "lcm",passes
            else:
                keep.append((d,f))
            right = lcm(right,d)
        if len(keep) == len(terms):
            return "unknown",len(terms)
        terms = keep
    raise AssertionError("all first-order pairs disappeared")


def main():
    ap = ArgumentParser()
    ap.add_argument("--bound", type=int, default=1000000)
    n = ap.parse_args().bound
    counts = Counter()
    methods = Counter()
    largest = 0
    for p,q,A,B,L in cases(n):
        counts[A*B*L] += 1
        method,t = solve(p,q,A,B,L)
        if method == "unknown":
            raise AssertionError((p,q,A,B,L,t))
        methods[method,t] += 1
        largest = max(largest,L)
    assert counts == independent_cases(n)
    print("odd K with two distinct primes and a repeated factor, K <=",n)
    print("indices",len(counts),"profiles",sum(counts.values()),"maximum L",largest)
    print("method, rounds, count", sorted(methods.items()))
    print("All profiles excluded by the coordinate test.")


if __name__ == "__main__":
    main()
