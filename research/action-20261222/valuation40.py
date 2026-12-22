"""G1315–1317. Exact expansion terms and the dependence on even indices."""
from fractions import Fraction as Q
from math import factorial


def v2(m):
    assert m
    return (abs(m)&-abs(m)).bit_length()-1


def terms(s,N):
    for d in range(N//4+1):
        for c in range((N-4*d)//3+1):
            for b in range((N-4*d-3*c)//2+1):
                a=N-4*d-3*c-2*b
                yield a,b,c,d


def coefficient(s,row):
    y=Q(1)
    for j in range(sum(row)):
        y*=Q(s-2*j,2)
    for m in row:
        y/=factorial(m)
    return y


def reduce_at_min(s,N):
    support=set()
    for row in terms(s,N):
        a,b,c,d=row
        val=sum(m.bit_count()-2*m for m in row)+a
        exp=val+N-N.bit_count()
        assert exp>=0
        if N<=30:
            number=coefficient(s,row)*2**a
            assert v2(number.numerator)-v2(number.denominator)==val
        # Strict lower valuation for the pure A^N term when v(A)<1.
        if a<N:
            assert exp*3-a > -N
        if exp==0:
            support.add(row)
    return support


def possible(M):
    return {(2*(M-j),j,0,0) for j in range(M+1) if (j&M)==j}


sizes=[]
for s in range(1,66,2):
    N=2*s+2
    found=reduce_at_min(s,N)
    assert found==possible(N//2)
    sizes.append(len(found))
print("finite cross-check s=1,3,...,65: leading monomials",sizes)
# Negative control: dropping C at an arbitrary odd index is not valid.
row=(0,0,1,0)
assert row in reduce_at_min(1,3)
print("odd index 3 retains C")
for s in range(1,18,2):
    N=2*s+2
    for a,b,c,d in [(0,1,2,3),(1,2,-3,4),(1,1,0,1)]:
        coeff=sum(coefficient(s,row)*(2*a)**row[0]*b**row[1]*
                  c**row[2]*d**row[3] for row in terms(s,N))
        scaled=coeff*2**(N-N.bit_count())
        assert scaled.denominator%2==1
        assert scaled.numerator%2==pow(a*a+b,N//2,2)
print("exact specialized expansions s<=17 at three integral coefficient tuples")
