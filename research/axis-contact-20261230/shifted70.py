"""Boundary determinants with an odd low degree q, as exact rational identities."""
from fractions import Fraction as Q
from math import comb
from sympy import symbols, Matrix, expand, factor


def coeff(b,t,N):
    return sum(b**k*comb(N-k,k)*binom(t,N-k) for k in range(N//2+1))


def binom(t,n):
    c=Q(1)
    for i in range(n):
        c*=(t-i)/(i+1)
    return c


def H(r,A,C,v):
    term=value=Q(1)
    for j in range(r):
        term*=(r-j)*(A+j)*v/((j+1)*(C+j))
        value+=term
    return value


def cases():
    from math import gcd
    cnt=0
    for q in range(5,16,2):
        for h in range(1,8):
            if gcd(q,h)>1:continue
            d=(q-1)//2
            for a in (1,2):
                w=a*h
                n=h+2*w+1
                p=q*w+d*h
                assert q*(n-1)-2*p==h
                assert sum((p-i)%q==0 for i in range(1,q+1))==1
                M,e=divmod(n,2)
                C=Q(1,2)+e
                for i in range(d+2,q):
                    t=Q(p-i,q)
                    if t.denominator==1:continue
                    A=M+e-t-1
                    assert A>0 and 2*A-C==Q(1,2)+Q(h+2*i-2*q,q)
                    for b in (Q(-3,2),Q(5,7)):
                        u=2*coeff(b,t,n)+coeff(b,t,n-1)
                        v=coeff(b,t+1,n)
                        assert u*(t+1)==(2*t+2-n)*v
                        assert v==binom(t+1,M+e)*comb(M+e,M)*b**M*H(M,A,C,-1/(4*b))
                        cnt+=1
    print("Nonintegral shifted-power identities",cnt)


def initial():
    b,w,h=symbols("b w h")
    n=2*w+h+1
    A=1-4*b
    for r in (0,w):
        D=Matrix([[b,-2*b-r*A/n],[-2*b,1]]).det()
        assert factor((D-b*A*(1-2*r/n)))==0
    print("Initial determinants",b*A,b*A*(h+1)/n)


if __name__=="__main__":
    initial()
    cases()
