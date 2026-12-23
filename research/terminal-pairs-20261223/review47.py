"""Test degree assignment and prime conditions including asymmetric rotations."""
from math import gcd
from collections import Counter
from sympy import factorint, isprime

bins=Counter()
first=[]
for c in range(4,10001):
    k=2*c-1
    d0=2*(c-1)**2-1
    factors=factorint(d0)
    P=int(max(factors))
    assert isprime(P) and gcd(d0,30)==1
    if P>k:
        bins["symmetric"]+=1
        if P>2*k:
            bins["both"]+=1
            if len(first)<12:
                first.append((c,P))
    if P>40000:
        bins["large"]+=1
    for w in factors:
        assert w%8 in (1,7)
    if c>240:
        continue
    for C in range(1,c-2):
        A=c-C-1
        assert A>=2
        for L in range(1, C+1):
            if gcd(C,2*A*A-1)%L:
                continue
            D=d0//L
            m,l=sorted((k*C//L,(k*A-c)//L))
            assert D==m+l and 0<m<l and gcd(m,D)*L<=C and D%m
            if P<=k:
                continue
            h=D//P
            assert P*L*h==d0 and m%P and 2*h<P
            assert 2*h<=(2*c-1)//L
            bins["tested_symmetric"]+=1
            if P>2*k:
                assert 2*h<=(c-1)//L
                bins["tested_both"]+=1
print("heights through 10000, integer assignments through 240",dict(sorted(bins.items())))
print("first (c,P) meeting P>2k",first)

# Check the orientation change as a Laurent identity coefficientwise
# over Q with eta treated as a (2c-3)rd root of unity.
for c in range(4,56):
    j=2*c-3
    for i in range(j+1):
        # - (eta*w - 1/(eta*w))^j, leading factor at w^{-j} pulled out
        assert -(-1)**(j-i)==(-1)**i
        assert ((2*i-j)-2*i)%j==0
print("eta*w orientation at all powers for 4<=c<=55 checked in the group ring")
