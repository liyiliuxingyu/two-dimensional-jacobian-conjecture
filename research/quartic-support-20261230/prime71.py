"""Exact rational reductions and prime-power coefficient valuations."""
from fractions import Fraction as Q
from math import gcd,comb
from itertools import product


def rising(u,m):
    v=Q(1)
    yield v
    for j in range(m):
        v*=u+j
        yield v


def order(n,p):
    assert n!=0
    count=0
    while n%p==0:
        count+=1
        n//=p
    return count


def reduce(a,p):
    assert a.denominator%p
    return (a.numerator*pow(a.denominator,-1,p))%p


tested=exceptions=0
for q in [5,7,9,15,21,25,27,33,35,45,49,55,63,75]:
    for a,h in product(range(1,5),range(1,18)):
        if gcd(h,q)!=1: continue
        d=(q-1)//2
        p=(q*a+d)*h
        M,E=divmod((2*a+1)*h+1,2)
        C=Q(1,2)+E
        A=M+E-Q(p,q)
        den=list(rising(C,M))
        for prime in (3,5,7,11):
            if q%prime:continue
            z=prime**order(q,prime)
            U=reduce(z*A,prime)
            left=[reduce(num*comb(M,j)*den[M]/den[j]*z**j,prime)
                  for j,num in enumerate(rising(A,M))]
            assert left[-1]==pow(U,M,prime)!=0
            for i in range(d+2,q):
                if (p-i)%prime or (p-i)%q==0:continue
                Ap=A-Q(q-i,q)
                right=[reduce(num*comb(M,j)*z**j/den[j],prime)
                       for j,num in enumerate(rising(Ap,M))]
                assert right[0]==1 and not any(right[2:])
                tested+=1
                if right[1]:
                    assert prime==3 and E==1
                    x=(-pow(right[1],-1,prime))%prime
                    if sum(c*pow(x,j,prime) for j,c in enumerate(left))%prime==0:
                        assert gcd(q,p-i)%3==0 and M%3==2 and (i+2*h)%9==0
                        assert order(gcd(q,p-i),3)==1
                        assert order((z*Ap).numerator,3)==1
                        exceptions+=1
assert gcd(15,208-10)==3 and order(208-10,3)==2
print("Local tests at primes dividing both integers",tested)
print("Surviving reductions at three (before testing other primes)",exceptions)
tested=0
for prime in (3,5,7,11,13,17,19,23,29,31):
    M=prime
    while M<=3200:
        for E in (0,1):
            C=2*E+1
            D=(M-1)//(prime-1)
            assert gcd(D,M)==1
            v=0
            for k in range(1,M+1):
                # Ratio of the coefficients of the reversed polynomial, with the
                # prime-adic units removed. The denominator two is also a unit.
                v+=order(M-k+1,prime)+order(C+2*(M-k),prime)-order(k,prime)
                if k<M:
                    assert (prime-1)*v>=k and v*M>k*D
                else:
                    assert v==D
                tested+=1
        M*=prime
print("Prime-power nonleading coefficients through M=3200 for 10 primes",tested)
