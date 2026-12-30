"""Exact finite checks for G3738-G3742, without geometric realizability."""
from math import gcd
from fractions import Fraction as Q

# The formal lemmas prove the bounds, independently check the small alternatives.
special = [(s,f,g) for s in range(2,4) for f in range(2,4) for g in range(1,4)
           if ((s-1)*f+1)*g <= 3]
assert special==[(2,2,1)]
print("one successor, sigma > 1:",special)
for mass in (1,5):
    j=5//mass
    assert j*mass==5 and gcd(j,2)==1
    print("exceptional backward ratios",Q(3,mass),"->",Q(2,mass))

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

# The following families in f are symbolic identities.
from sympy import symbols, expand
x=symbols("f")
for a in divisors(3):
    j=3*x+3//a
    W=2*j-3*x
    assert expand(a*W-3*(2+a*x))==0
    print("positive zero",a,j,"J/M = 3")
assert expand(2*(3*x+3)-3-3*(1+2*x))==0
print("negative zero, h = 3: J/M = 3")

rows=[]
def record(L,a,f,j):
    W=2*j-3
    assert gcd(f,j)==1 and W>j
    if L==1:
        assert (j-3)%f==0
        cost=(j-3)//f
    else:
        assert f>1 and W%f==0
        cost=W//f
    assert (a-1)*(j-3)+cost==3
    M=L+f*(a+1)
    J=a*W
    assert j*M-f*J==W
    assert J//gcd(M,J)<=3
    rows.append((L,a,f,j,W,M,J,Q(J,M)))

for f in divisors(2):
    record(1,1+2//f,f,3+f)
for b in (1,2):
    for r in divisors(b):
        a=1+r
        j=3+b//r
        W=2*j-3
        if W%(3-b)==0:
            record(0,a,W//(3-b),j)
assert [r[:4] for r in rows]==[(1,3,1,4),(1,2,2,5),(0,2,7,5),(0,3,5,4)]
print("L a f j W M J J/M")
for row in rows:
    print(*row)
