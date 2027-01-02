"""Check G3516 and the algebra of the two degree estimates over exact fields."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from sympy import Poly, Rational, cancel, diff, symbols, degree, expand
t=symbols("t")
cases=0
for f in (1+t,1+t**3,(1+t)**5,(2-t)**2*(t-1)**3*(1+t**2),1+3*t**2-7*t**4):
    d=int(degree(f,t))
    for a in range(1,5):
        for b in range(-4,4*d+4):
            if b in {0,a*d} or gcd(a,b)!=1:
                continue
            A=Rational(a,b)*t*diff(f,t)-f
            B=-Rational(a,b)*t*diff(f,t)
            assert expand(f+A+B)==0 and expand(a*t*diff(f,t)+b*B)==0
            FA,FB=Poly(A,t),Poly(B,t)
            assert FA.degree()==FB.degree()==d
            assert FA.gcd(FB).monic()==Poly(f,t).gcd(Poly(diff(f,t),t)).monic()
            assert FA.gcd(FB).degree()<d
            # d log Z / d X on the critical parameter
            assert cancel((a*diff(B,t)/B-b/t)*B+a*diff(A,t))==0
            cases+=1
print("critical identities",cases)
count=[0,0,0]
for a,d,b,B in product(range(2,6),range(1,7),range(-7,27),range(1,12)):
    if gcd(a,b)!=1:
        continue
    h=abs(a*d-b)
    for D in range(1,h*B//d+1):
        for u in range(-B-3,4):
            v=F(b*u+(D if b>a*d else -D),a)
            vals=[min(0,d*u),-B,v]
            if vals.count(min(vals))<2:
                continue
            assert d*u>=-B and v>=-B
            if b>a*d:
                assert v==-B
                count[0]+=1
            elif b>0:
                assert d*u==-B
                count[1]+=1
            else:
                count[2]+=1
print("second-axis necessary equalities, upper middle lower",count)
tests=last=0
for a,R,diff0,k,l0 in product(range(2,11),range(2,21),range(1,21),range(1,6),range(5)):
    d=R+diff0
    h=a*d-1
    l=R*k
    gamma=l+l0
    z=F(gamma-l)+F(l,R)
    if l==R==gamma and (a+1)*R>h:
        assert diff0<=a*diff0-1<R
        z+=F(R-diff0,diff0)*F(a*diff0-1,h)
        last+=1
    assert 2*z+l-gamma>=1+F((a+1)*gamma,h)
    tests+=1
print("G3529 inequalities",tests,"including final gap",last)
