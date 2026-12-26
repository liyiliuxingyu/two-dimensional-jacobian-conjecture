"""Check G1904--1919 including the exceptional prime powers, with exact arithmetic."""
from math import gcd
from fractions import Fraction as F
from sympy import factorint, primerange, isprime, divisors

def lower_log(x):
    t=F(x-1,x+1)
    return 2*sum(t**(2*i+1)/(2*i+1) for i in range(12))
assert lower_log(7)>F(35,18) and lower_log(11)>F(33,16)
print("lower bounds for log 7 and log 11",lower_log(7),lower_log(11))

# For small h, check the exact count as well as existence of the isolated denominator.
primes=list(primerange(2,50001))
from bisect import bisect_right
counts=choices=eq=0
for P in primes:
    if P<7:
        continue
    h=P
    b=1
    while h<50000:
        left=(b+1)*(bisect_right(primes,h)-1)
        right=h-h//P
        assert left<=right
        counts+=1
        eq+=left==right
        if h<=500:
            for w in range(1,19):
                Q=w*P
                for v in range(1,h):
                    if v%P==0:
                        continue
                    T=max(factorint(1+Q*v))
                    if T<=h:
                        continue
                    assert isprime(T) and Q%T and (1+v*Q)%T==0
                    assert sum((1+Q*i)%T==0 for i in range(1,h))==1
                    choices+=1
                    break
                else:
                    raise AssertionError((P,h,Q))
        b+=1
        h*=P
print("powers h below 50000, equalities, isolated denominators",counts,eq,choices)

# Check the
# degree formulas and condition on gcd for all integer heights <=450.
from collections import Counter
cases=Counter()
for c in range(4,451):
    D0=2*(c-1)**2-1
    fac=factorint(D0)
    om=sum(fac.values())
    assert min(fac)>=7
    for C in range(1,c-2):
        A=c-C-1
        for L in divisors(gcd(C,2*A*A-1)):
            D=D0//L
            k=2*c-1
            m,l=sorted((k*C//L,(k*A-c)//L))
            assert D==m+l and m<l
            assert gcd(D,m)==gcd(D,C//L)<=(c-1)//L
            if len(fac)==1 or om<=2:
                cases["first"]+=1
            elif om==3:
                if L==1:
                    assert max(fac)<=(2*c-1) or max(fac)**2>D0
                else:
                    assert sum(factorint(D).values())<=2
                cases["three"]+=1
            else:
                cases["other"]+=1
assert factorint(2737)=={7:1,17:1,23:1} and 2737//23==119
assert factorint(5831)=={7:3,17:1} and 5831//17==343
print("arithmetic assignments through c=450",dict(sorted(cases.items())))

# Directly compare two computations of the numerator polynomial in (1907).
# In the small samples, no factorization of Phi_N modulo T is used.
from random import Random
from sympy import cyclotomic_poly, Symbol, Poly, ZZ
X=Symbol("X")
rng=Random(1907)
tests=0
for P,h,Q in [(7,7,7),(7,49,7),(11,11,11),(7,7,49),(13,13,13)]:
    N=Q*h
    phi=Poly(cyclotomic_poly(N,X),X,domain=ZZ)
    assert phi.degree()==N-N//P
    for v in range(1,h):
        if v%P==0:
            continue
        T=max(factorint(Q*v+1))
        if T<=h:
            continue
        for rep in range(3):
            r=1+rng.randrange((h-1)//2)
            d=[1]*r+[-1]*r+[0]*(h-2*r)
            rng.shuffle(d)
            b=[rng.randrange(2) for _ in range(N)]
            A=[0]*N
            B=[0]*N
            for i,a in enumerate(d):
                A[Q*i*(h-v)%N]=a
            for i,a in enumerate(b):
                B[i*(1+Q*v)%N]=a
            def poly(c):
                return Poly.from_list(c[::-1],gens=X,domain=ZZ)
            cp=(poly(A)*poly(B)).rem(Poly(X**N-1,X))
            vec=[int(cp.nth(i)) for i in range(N)]
            assert max(map(abs,vec))<=r
            group=[vec[j]-vec[j% (N//P)+(P-1)*(N//P)] for j in range(N-N//P)]
            assert cp.rem(phi)==poly(group)
            assert all(i%T==0 for i in group)==all(i==0 for i in group)
            assert cp.rem(phi).is_zero==(poly(A).rem(phi).is_zero or poly(B).rem(phi).is_zero)
            tests+=1
print("integer convolutions with direct remainder",tests)
