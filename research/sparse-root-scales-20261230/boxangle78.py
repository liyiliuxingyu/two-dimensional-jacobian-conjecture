"""A separate interval proof of the phase bound, using exact rational endpoints."""
from fractions import Fraction as F
from dataclasses import dataclass

@dataclass(frozen=True)
class I:
    lo:F
    hi:F
    def __post_init__(self):
        assert self.lo<=self.hi
    def __add__(a,b):
        if not isinstance(b,I):b=one(b)
        return I(a.lo+b.lo,a.hi+b.hi)
    __radd__=__add__
    def __neg__(a):return I(-a.hi,-a.lo)
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return b+(-a)
    def __mul__(a,b):
        if not isinstance(b,I):b=one(b)
        vals=[x*y for x in (a.lo,a.hi) for y in (b.lo,b.hi)]
        return I(min(vals),max(vals))
    __rmul__=__mul__
    def __truediv__(a,b):
        assert b.lo>0
        return a*I(1/b.hi,1/b.lo)
def one(k):return I(F(k),F(k))
def ball(a):return I(F(a-1,10**7),F(a+1,10**7))
x,y=ball(4323611),ball(2222436)
for k,box in [(432361057767,x),(222243594030,y)]:
    assert box.lo<F(k-100,10**12) and F(k+100,10**12)<box.hi

# C=A+iB, C_d=A1+iB1, C_dd=A2+iB2
# Parameters s=4-d, 3<=s<=4. Use real and imaginary parts throughout.
def phase(s):
    x2,y2=x*x,y*y
    h=x2-y2
    j=2*x*y
    k=x*(x2-3*y2)
    m=y*(3*x2-y2)
    A=((k*s-3*h)*s+6*x)*s-6
    B=((m*s-3*j)*s+6*y)*s
    A1=-((3*k*s-6*h)*s+6*x)
    B1=-((3*m*s-6*j)*s+6*y)
    A2=6*k*s-6*h
    B2=6*m*s-6*j
    R=A*A+B*B
    assert R.lo>0
    return (A*B2-B*A2)/R-2*((A*A1+B*B1)/R)*((A*B1-B*A1)/R)

def check(lo,hi,j):
    try:
        angle=phase(I(lo,hi))
    except AssertionError:
        angle=None
    if angle is not None and angle.lo>F(1,20) and angle.hi<F(3,10):
        return 1,j
    assert j<20
    t=(lo+hi)/2
    n,b=check(lo,t,j+1)
    m,c=check(t,hi,j+1)
    return n+m,max(b,c)
print("s in [3,4], leaves and maximum depth",*check(F(3),F(4),0))
print("on the full rectangle 1/20 < phase second derivative < 3/10")
