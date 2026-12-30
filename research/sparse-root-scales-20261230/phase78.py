"""Exact Gaussian-integer and Bernstein checks. All real inequalities rational."""
from flint import fmpz_poly as P
from math import comb
from fractions import Fraction
L=10**12
a,b=432361057767,222243594030
radius=10**10
assert 4*(a*a+b*b)<(L-1000)**2

# Gaussian polynomial pairs
def mul(A,B):
    x,y=A
    v,w=B
    return (x*v-y*w,x*w+y*v)
def add(A,B):
    return (A[0]+B[0],A[1]+B[1])
def scale(n,A):
    return (n*A[0],n*A[1])
def derivative(A):
    return tuple(x.derivative() for x in A)
def conj(A):return A[0],-A[1]
def horner(C,z,unit):
    h=1
    A=(P([C[0]]),P([]))
    for x in C[1:]:
        h*=unit
        A=add(mul(A,z),(P([x*h]),P([])))
    return A,h

# R(a/L+ib/L+x) times L^4 has exact Gaussian coefficients.
R,H=horner([32,-32,24,-12,3],(P([a,L]),P([b])),L)
sizes=[Fraction(int(R[0][i])**2+int(R[1][i])**2,H**2) for i in range(5)]
assert sizes[0]<Fraction(1,10**22)
assert sizes[1]>6**2 and all(t<100**2 for t in sizes[2:])
assert Fraction(1,10**11)+sum(Fraction(100,radius**i) for i in range(2,5))<Fraction(6,radius)
print("one simple root in radius",Fraction(1,radius))

# C(d)=((4-d)alpha)^3-3((4-d)alpha)^2+6(4-d)alpha-6
C,T=horner([1,-3,6,-6],(a*P([4,-1]),b*P([4,-1])),L)
C1=derivative(C)
C2=derivative(C1)
p=mul(C,conj(C))[0]
U=mul(add(mul(C,C2),scale(-1,mul(C1,C1))),mul(conj(C),conj(C)))[1]
V=p**2
def bound(A,n):
    assert A.degree()<=12
    # (1+x)^12 A(1/(1+x))/T^4 with x>=0, coefficientwise
    ct=[sum(int(A[i])*comb(12-i,j) for i in range(13-j)) for j in range(13)]
    assert all(c>n*T**4*comb(12,j) for j,c in enumerate(ct))
    return min(c//(T**4*comb(12,j)) for j,c in enumerate(ct))
print("lower integer bounds",bound(U,2),bound(V-U,30))
# For |alpha_center|, |alpha|<=1/2 and 0<=d<=1:
# |C|,|C'|,|C''| <=38,15,5; derivatives in alpha <=120,66,24.
uErr=(24*38+5*120+2*15*66)*38**2+(5*38+15**2)*2*38*120
vErr=4*38**3*120
assert uErr+vErr<radius//100
print("error numerators over",radius,":",uErr,vErr)
print("0 < phase second derivative < 1")
