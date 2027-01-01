"""Local integer checks for G7188--7207. No search for Keller pairs."""
from fractions import Fraction as Q
from math import gcd, floor, factorial
from itertools import product, combinations_with_replacement

def intervals():
    n = entries = 0
    for M,s,N,Z,r in product(range(5,15), range(1,7), range(1,9), range(1,6), (1,3)):
        if (M*N-1)%s or gcd(Z,s) != 1:
            continue
        p = r + Q(M*Z,s)
        t = p - Q(Z,N*s)
        assert (t*N).denominator == 1
        for k in (1,2,4):
            partial = {(h,a) for h in range(1,k*N+1)
                       for a in range(floor(h*t)+1, floor(h*p)+1)}
            taylor = {(j,a) for j in range(k*N)
                      for a in range(floor(-j*t)+1,floor(Q(k*Z,s)-j*p)+1)}
            assert {(k*N-j,a+k*N*t) for j,a in taylor} == partial
            triangle = {(m,j) for m in range(1,k*Z+1)
                        for j in range(k*N) if Z*j<m*N and (m*N-Z*j)%s==0}
            assert {(s*(a+j*p),j) for j,a in taylor} == triangle
            if Z==1:
                assert len(triangle)==sum(l*N//s for l in range(1,k+1))
            n += 1
            entries += len(partial)
    print("three-way integer windows =",n,"positions =",entries)

def coeffs():
    total = 0
    for D,k in product(range(8), range(1,9)):
        # Expand (1+c_1*t+...+c_D*t^D)^k in the c variables.
        support = set()
        counts = {}
        for seq in combinations_with_replacement(range(D+1),k):
            e = tuple(seq.count(i) for i in range(1,D+1))
            j = sum(seq)
            assert sum(i*h for i,h in enumerate(e,1))==j
            u = factorial(k)//factorial(k-sum(e))
            for a in e:
                u //= factorial(a)
            assert u>0 and e not in counts
            counts[e] = u
            support.add(j)
            total += 1
        assert support == set(range(k*D+1))
        assert sum(counts.values())==(D+1)**k
    print("nonzero formal power coefficients =", total)
    n = 0
    for N,s,k in product(range(1,21),range(1,14),range(2,17)):
        D = N//s
        if D==0:
            continue
        z = set(range(1,k*D+1))
        z.update(h+j for h in range(1,D+1) for j in range(1,(k-1)*N//s+1))
        assert (set(range(1,k*N//s+1))-z) <= {k*N//s}
        n += 1
    print("long-orbit product ranges =",n)

def powers():
    n = matches = 0
    for r in (1,2,3):
        for a in product(range(-2,3),repeat=r):
            for b in product(range(-2,3),repeat=r):
                n += 1
                if all((b[i] if i==j else 0)==a[i]*a[j]
                       for i in range(r) for j in range(r)):
                    assert sum(x!=0 for x in a)<=1
                    matches += 1
    print("bilinear coefficient arrays =", n,"satisfying arrays =", matches)

def parts(n, m=1):
    if not n:
        yield ()
    for x in range(m,n+1):
        for seq in parts(n-x,x):
            yield (x,)+seq

def roots():
    n = zeros = 0
    for M,s,N in product(range(5,15),range(1,8),range(1,13)):
        if (M*N-1)%s:
            continue
        for q in range(N//s+1):
            e0=N-s*q
            for es in parts(q):
                value = Q(0)
                for e in es:
                    theta = M-Q(1,e)
                    l = theta.denominator
                    assert l==e
                    value += (-l*theta-1)*(e//l)
                if e0:
                    theta = Q(M,s)-Q(1,s*e0)
                    l = theta.denominator
                    assert l==e0
                    value += (-l*theta-1)*(e0//l)
                    zeros += 1
                assert value == -Q(M*N-1,s)-1
                n += 1
    print("root multiplicity patterns =",n,"with zero root =",zeros)

if __name__ == "__main__":
    intervals()
    coeffs()
    powers()
    roots()
    print("PASS - finite local identities only")
