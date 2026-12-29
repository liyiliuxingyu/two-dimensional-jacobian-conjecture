"""Exact checks of the counting estimates. No tables of finite simple groups."""
from fractions import Fraction as Q
from math import comb, factorial, gcd
from functools import cache
from itertools import combinations
from sympy import primerange


def valuation(a, p):
    assert a > 0
    s = 0
    while a % p == 0:
        a //= p
        s += 1
    return s


def affine():
    count = 0
    for p in primerange(2, 98):
        a = 1
        for d in range(1, 73):
            a *= p**d - 1
            if p == 2:
                assert 4*valuation(a,3) <= 3*d
                assert 144*valuation(a,13) <= 13*d
            elif p == 3:
                assert 16*valuation(a,5) <= 5*d
            else:
                assert 2**(3*valuation(a,2)) < p**(4*d)
            count += 1
    for n in range(13, 1001):
        a = factorial(n)//2
        assert 3*valuation(a,2) >= 2*n
        assert 6*valuation(a,3)+16*valuation(a,13) > 3*n
        assert 8*valuation(a,5) >= n
        assert 2**n > comb(n,2)**2
    print("linear groups", count, "alternating degrees 13..1000")


def total(n, b):
    if n % b:
        return 0
    return factorial(n)//(factorial(b)**(n//b)*factorial(n//b))


@cache
def inv(f, c, length, b):
    # f fixed letters and c nontrivial cycles of the same length
    if c == 0:
        return total(f,b)
    ans = 0
    for r in range(1, min(c,b//length)+1):
        ans += comb(c-1,r-1)*comb(f,b-length*r)*inv(
            f-b+length*r,c-r,length,b) if b-length*r<=f else 0
    for h in range(2,length+1):
        if length%h or b*h%length:
            continue
        r = b*h//length
        if r <= c:
            ans += comb(c-1,r-1)*h**(r-1)*inv(f,c-r,length,b)
    return ans


def partitions(X,b):
    if not X:
        yield ()
        return
    for rest in combinations(X[1:],b-1):
        B = (X[0],)+rest
        for tail in partitions(tuple(i for i in X if i not in B),b):
            yield (B,)+tail


def brute(n,s,l,b):
    perm = [(i+1 if (i+1)%l else i+1-l) if i<s else i for i in range(n)]
    ans = 0
    for part in partitions(tuple(range(n)),b):
        if all(tuple(sorted(perm[x] for x in B)) in part for B in part):
            ans += 1
    return ans


def subsets(n,s,l,k):
    return sum(comb(s//l,j)*comb(n-s,k-j*l) for j in range(k//l+1))


def verify_sets(bound):
    small = sets = blocks = ends = 0
    for n in range(5,bound+1):
        for s in range(5,n+1):
            for l in range(2,s+1):
                if s%l:
                    continue
                F = Q((n-s)*(n-s-1)+s,n*(n-1))
                for k in range(2,n//2+1):
                    assert Q(subsets(n,s,l,k),comb(n,k))<=F
                    sets += 1
                for b in range(2,n//2+1):
                    if n%b:
                        continue
                    a = inv(n-s,s//l,l,b)
                    if n<=10 or (n==12 and b in (4,6)) or (n==16 and b==8):
                        assert a == brute(n,s,l,b)
                        small += 1
                    ratio = Q(a,total(n,b))
                    if n>=15 and b>=3 and n==s:
                        assert ratio <= Q(2,n-1)
                        ends += 1
                    if b>=3 and 5*(s+1)<=2*n:
                        assert ratio <= Q((n-1-s)*(n-2-s)+s,(n-1)*(n-2))
                        blocks += 1
    print("invariant subsets",sets,"internal partitions",blocks,
          "boundary partitions",ends,"direct enumerations",small)
    inv.cache_clear()


def mean():
    for D in range(5,1001):
        a = sum((Q(1,min(5,D//gcd(D,j))) for j in range(D)),Q(0))/D
        formula = Q(1,5)+(Q(4,5)+Q(3,10)*(D%2==0)+
                           Q(4,15)*(D%3==0)+Q(1,10)*(D%4==0))/D
        assert a == formula and a <= Q(77,180)
        if D>=15:
            assert a <= Q(13,45)
        assert 1-a > Q(16*(D-1),25*(D+1))
    print("power averages for orders 5..1000")


def pairs():
    count = 0
    for n in range(5,18):
        for v in range(5,18):
            for E in range(2,n):
                for F in range(2,v):
                    # Orbits of the product permutation by direct traversal.
                    seen = set()
                    cycles = 0
                    for i in range(n):
                        for j in range(v):
                            if (i,j) in seen:
                                continue
                            cycles += 1
                            x,y = i,j
                            while (x,y) not in seen:
                                seen.add((x,y))
                                x = (x+1)%E if x<E else x
                                y = (y+1)%F if y<F else y
                    I = v*(E-1)+n*(F-1)-(E*F-E-F+gcd(E,F))
                    assert I == n*v-cycles and I >= v*(E-1)+(n-E)*(F-1)
                    count += 1
    print("pair permutations", count)


if __name__=="__main__":
    assert __debug__
    affine()
    verify_sets(90)
    mean()
    pairs()
    print("Finite exact checks passed.")
