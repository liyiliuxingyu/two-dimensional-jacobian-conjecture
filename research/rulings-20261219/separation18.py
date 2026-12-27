"""Exact tests of G239–242. These illustrations do not assume a Keller pair."""
from fractions import Fraction as Q
from math import gcd
from itertools import combinations
import sympy as a

if not __debug__:
    raise RuntimeError("Use a Python interpreter with assertions")


def coeff_interpolation(z, p):
    def product(t):
        r=Q(1)
        for v in t:
            r*=v
        return r
    return sum(p(x) / product(x-y for y in z if y != x) for x in z)


def denominator(n, r, same, other):
    # n+1 points, round-robin assignment; compute each possible group count.
    counts=[(n+1)//r + (i < (n+1)%r) for i in range(r)]
    assert sum(counts)==n+1
    return max(same*(x-1)+other*(n+1-x) for x in counts if x)


def estimates():
    for n in range(257):
        assert denominator(n,2,1,-1)==-(n%2)
        if n<=24:
            z=[Q(1+7*i,3-i*2) for i in range(n+1)]
            assert coeff_interpolation(z,lambda q:sum((j+2)*q**j for j in range(n+1)))==n+2
    c=[0,0,0]
    for x in range(2,39):
        for y in range(1,x):
            r=x//gcd(x,y)
            for n in range(73):
                if x%y:
                    assert denominator(n,r,x+1,-y)<=0
                    c[0]+=1
                assert denominator(n,r,x+1,y)<=x*n
                c[1]+=1
        for n in range(129):
            assert denominator(n,x,1-x,-1-x)==-(1+x)*n+2*(n//x)
            c[2]+=1
    print("G239–242 exact interpolation and bounds",*c)


def jac(p,q,t,u):
    return a.cancel(p.diff(t)*q.diff(u)-p.diff(u)*q.diff(t))


def charts():
    x,t,v,s,u,w,z,y=a.symbols("x t v s u w z y")
    for d in range(2,25):
        y1,z1=x**d*t,t*(x**d*t-1)
        y2,z2=1+x**d*v,v*(1+x**d*v)
        for yy,zz in ((y1,z1),(y2,z2)):
            assert a.expand(x**d*zz-yy*(yy-1))==0
        f=v+x**(-d)
        assert a.cancel(y1.subs(t,f)-y2)==a.cancel(z1.subs(t,f)-z2)==0
        assert jac(x,f,x,v)==1
        # alpha = -d t dx/(d-1)-x dt/(d-1).
        assert a.cancel(-d*f-x*f.diff(x)+d*v)==0
        assert a.cancel(x*f.diff(v)-x)==0
        assert a.diff(-x/(d-1),x)-a.diff(-d*v/(d-1),v)==1
    print("G241 two affine charts, overlap and primitive",23)
    for e in range(2,19):
        h=s**e
        b=s**(-e-1)+u/(e*s**(e-1))
        assert jac(h,b,s,u)==1
        z0=a.expand(s**(e+1)*b)
        assert z0==1+s**2*u/e
        w0=a.cancel((z0**e-1)/s**2)
        assert a.Poly(w0,s,u).as_expr().subs(s,0)==u
        assert a.cancel(h**(e+1)*b**e-1-s**2*w0)==0
        # The powers below attain both inequalities of (242e).
        for k in range(1,5):
            j=e*k//gcd(e,2)
            n=e*j
            ordp=(e+1)*j-2*j//e
            assert n==e*j and e*ordp==(e+1)*n-2*(n//e)
            assert e*ordp+(1-e)*n==2*(n-n//e)
        root=a.Symbol("r",nonzero=True)
        # The following expression already has r**e replaced by 1.
        moved=root**(-1)*(u+e*(1-1/root)/s**2)
        assert a.cancel(1+s**2*root**2*moved/e-root*z0)==0
        assert a.cancel(root*moved.diff(u))==1
    print("G242 cyclic charts and sharp leading orders",17,68)


def chains():
    x,y=a.symbols("x y")
    # Consecutive companions differ by w -> c*w + A(z).
    used=0
    for i,j in combinations(range(7),2):
        for d in range(2,6):
            q=x**d+x+3
            p=a.Poly(y**i*(y-q)**(j-i)+x*y**i+x**2,x,y)
            q1=a.Poly(p.as_expr().subs(y,q-3*y),x,y)
            assert p.degree(x)+q1.degree(x)>=d*p.degree(y)
            used+=1
    print("G240d degree comparisons including cancellation",used)


if __name__=="__main__":
    estimates()
    charts()
    chains()
