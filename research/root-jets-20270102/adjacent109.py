"""Local identities and boundary examples for G7368--7387."""
import sympy as sy
from math import prod, factorial
from fractions import Fraction as Q

x=sy.Symbol("x")
def weight(h,b,U):
    return sy.expand(h*sy.diff(U,x)-b*sy.diff(h,x)*U)

def alpha(B,j):
    n=Q(j-1,B)
    return -B**j*prod(n-i for i in range(j))/factorial(j)/(j-1)

def values():
    n=0
    for k in range(3,24):
        B=3*k
        for j in (2,k,k+1):
            t=alpha(B,j)
            assert t!=0
            # Laurent coefficient in t, without shifting the local variable.
            c=sum(sy.binomial(sy.Rational(j-1,B),i)*(B-1)**i*
                  sy.binomial(sy.Rational((j-1)*(B-1),B),j-i)*(-1)**(j-i)
                  for i in range(j+1))
            assert -(j-1)*t==c
            n+=1
    print("adjacent values from two expansions",n)

def identities():
    h=sy.Function("h")(x)
    u=sy.Function("u")(x)
    a=sy.Symbol("a")
    assert sy.expand(weight(h,a+1,h*u)-h*weight(h,a,u))==0
    assert weight(h,3,h**3)==0
    assert sy.expand(sy.diff(weight(h,1,u),x)-h*u.diff(x,2)+u*h.diff(x,2))==0
    L=sy.Function("L")(x)
    A=sy.Function("A")(x)
    T=sy.Function("T")(x)
    R=sy.expand(T**2-A**2*L**2)
    assert sy.expand(R-(T-A*L)*(T+A*L))==0
    print("primitive shift, integer kernel, Wronskian derivative, square difference")

def samples():
    num=0
    for D in range(1,9):
        for k in range(3,12):
            R=k*D
            h=x**R+x+3
            H=h.diff(x)
            assert sy.gcd(h,H,x)==1
            b=2+sy.Rational(k-1,k)
            U=x+2
            T=x**(D+1)+3*x+1
            a=weight(h,b,U)
            t=weight(h,3,T)
            assert sy.degree(a,x)<=R
            assert sy.degree(t,x)<=R+D
            assert sy.rem(a+b*U*H,h,x)==0 and sy.rem(t+3*T*H,h,x)==0
            num+=1
    print("bounded primitive samples",num)
    for k in range(3,30):
        for D in range(2,40):
            assert (k*D<=2*D+2)==((k,D)==(3,2))
    print("boundary for D>=2 in tested range: k=3 and D=2")

def critical():
    # These examples do not satisfy all the hypotheses of a Keller pair.
    for D in (1,2):
        T=x**(D+1)+1
        A=x
        C=x**(2*D-2)+1
        h=sy.expand(T**2-A**2*C)
        assert sy.degree(h,x)==2*D+2
        assert sy.gcd(h,A,x)==sy.gcd(h,h.diff(x),x)==sy.gcd(h,T,x)==1
        L=sy.rem(T*sy.invert(A,h,x),h,x)
        assert sy.rem(L**2-C,h,x)==0
        assert sy.degree(L,x)>D
        print("square-only boundary example",h,"interpolation degree",sy.degree(L,x))

if __name__=="__main__":
    values()
    identities()
    samples()
    critical()
    print("PASS - local identities, finite examples and a sharp degree test")
