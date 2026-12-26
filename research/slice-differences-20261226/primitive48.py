"""Finite remainder for the large prime in the primitive-frequency equation."""
from bisect import bisect_right
from fractions import Fraction as F
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def sieve(limit):
    marks = bytearray(b'\x01')*(limit+1)
    marks[0:2] = b'\x00\x00'
    for r in range(2,isqrt(limit)+1):
        if marks[r]:
            for t in range(r*r,limit+1,r):
                marks[t] = 0
    return [j for j in range(2,limit+1) if marks[j]]


primes = sieve(115000)
assert F(27,29)*F(29,31)-F(5,4)*F(3,20)>F(2,3)
assert F(5,7)*F(4998,5000)-F(5,40)>F(10,17)
assert F(11,4)**20 < (29*31)**3 and F(11,4)**10 < 35000
assert 5000**3 > 23**7


def large_factor(a,h):
    for t in primes:
        if t>h:
            break
        while a%t==0:
            a//=t
    return a>1


def witness(h,P):
    for v in range(1,h):
        b = 1+P*v
        if gcd(v*b,h)==1 and large_factor(b,h):
            return v
    raise AssertionError((h,P))


def counting(h,q,L,k):
    a,b=L-k,h-1-L+k
    assert a>0
    # integer-only sufficient subchecks speed up the factorial estimate
    if a>=2*b or (q**3>=h**2 and 2*a>=3*b):
        return []
    if q**a>=h**b:
        return []
    assert primes[-1]**a>=h**b
    ans = []
    for P in primes:
        if P<=q:
            continue
        if P**a>=h**b:
            break
        ans.append((P,witness(h,P)))
    return ans


total = pairs = 0
for p in primes:
    if p>=29:
        break
    if p<7:
        continue
    records = []
    for q in primes:
        if q>=5000:
            break
        if q<=p:
            continue
        pairs+=1
        h = p*q
        k = bisect_right(primes,h)-2
        L = (p-2)*(q-2)
        for P,v in counting(h,q,L,k):
            records.append((q,P,v))
    total+=len(records)
    print("p, count, largest q,P,v",p,len(records),
          [max((row[j] for row in records),default=0) for j in range(3)])
print("pairs, triples",pairs,total)
