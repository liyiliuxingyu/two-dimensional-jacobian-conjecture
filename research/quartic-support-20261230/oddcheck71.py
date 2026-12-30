"""Tests at the first column, Laurent chart and finite coefficient identities."""
from math import comb
from fractions import Fraction as Q
import sympy as s

total=0
for r in range(3,23):
    for k in range(38):
        N=r*k
        J=N//(r-1)
        values=[0 if j<k else (-1)**(j-k)*comb(j,k) for j in range(J+1)]
        assert values[k]==1
        for j in range(J+1):
            assert 2*(N-r*j)*values[j]-(2*r*j*values[j-1] if j else 0)==0
            total+=1
print("Odd obstruction columns, including k=0",total)
W,Q0,f,S,t,h=s.symbols("W Q f S t h")
for D,V in [(f-1,W*Q0),(f,(W*Q0**2)**2)]:
    J=V.diff(W)
    U0=S/D
    p=s.cancel((D*J).subs({Q0:U0,W:f/U0**2},simultaneous=True))
    assert p==(S if D==f-1 else 2*S**2)
    print("Enlarged condition",V,p,"pole in",U0)
A,C,z,y,a,x=s.symbols("A C z y a x")
for n in range(1,11):
    F=sum(s.rf(A,j)*s.rf(C-A,n-j)*x**j/(s.factorial(j)*s.factorial(n-j)) for j in range(n+1))
    assert s.expand(x*(1-x)*F.diff(x,2)+((1-n+A)*(1-x)-C)*F.diff(x)+n*A*F)==0
    H=F.subs({A:C+y})
    assert s.expand(x*(y+C)*(H.subs(y,y+1)-H)+y*(H.subs(y,y-1)-H)-(x-1)*n*H)==0
print("Bivariate ODE and finite differences through 10")
def binom(x,k):
    p=Q(1)
    for i in range(k):
        p=p*(x-i)/(i+1)
    return p
b=Q(6,29)
for p in (31,42):
    exp=Q(p,29)
    assert binom(exp,4)+3*b*binom(exp,3)+b*b*binom(exp,2)==0
    print("Exponent",exp,"coefficient at 4 is zero")
