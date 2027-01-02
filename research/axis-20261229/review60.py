"""Audit selected identities from volumes 59 and 60 over exact rings."""
from itertools import combinations
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")


def factors():
    x,y = sp.symbols("x y")
    P,Q = y**2+1,x*(x-1)
    r,s = P*x, P*(x-1)
    assert all(sp.rem(t,P,y)==0 for t in (r,s))
    assert sp.rem(r*s,Q,x)==0
    assert all(sp.rem(t,Q,x)!=0 for t in (r,s))
    assert 2*(sp.Poly(r,x,y).total_degree()-2)==2
    assert sp.diff(P,y)*sp.diff(Q,x)!=1
    print("degree equality: each separately, no simultaneous unit")


def exponent_jets():
    # Two circuits, with and without a pure second derivative.
    t = sp.Symbol("t")
    def jet(aa,kk,mm,x,y):
        def ev(i,j):
            return sp.Poly(sum(m*a**i*k**j*sum((a*x+k*y)**n/sp.factorial(n)
                          for n in range(5)) for a,k,m in zip(aa,kk,mm)),t)
        def order(poly):
            return min((k for k, in poly.monoms() if poly.nth(k)!=0),default=sp.oo)
        g,x1,y1,xx,xy,yy,yyy=(ev(i,j) for i,j in
            ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(0,3)))
        d=xx.nth(0)*yy.nth(0)-xy.nth(0)**2
        return tuple(map(order,(g,x1,y1,yy,yyy))),d
    a,d=jet([0,1,2,3],[0,1,3,4],[1,-1,-1,1],-6*t,5*t)
    # Here G_XY=5 and G_YY=6.
    assert d!=0 and a[:2]==(2,1) and a[2]>=2
    b,e=jet([0,1,4,9],[0,1,2,3],[-1,3,-3,1],-t**2/2,t)
    assert e!=0 and b[:2]==(3,1) and b[2]>=3 and b[3:]==(1,0)
    c,f=jet([0]*4,[0,1,2,3],[-1,3,-3,1],-t**2/2,t)
    assert f==0 and c[1]==sp.oo
    print("Hessian cases:",(d,a),(e,b),"collinear", (f,c))


def wronskian():
    u,v=sp.symbols("u v")
    seen=0
    for n in range(4,10):
        B=u**n+2*v**n
        for b,c in combinations(range(1,n),2):
            if c-b<2:
                continue
            C=u**b*v**(n-b)+3*u**c*v**(n-c)
            W=sp.diff(B,u)*sp.diff(C,v)-sp.diff(B,v)*sp.diff(C,u)
            R=sp.Poly(W,u,v)
            assert R.total_degree()==2*n-2
            assert min(a for a,_ in R.monoms())==b-1
            assert min(a for _,a in R.monoms())==n-c-1
            d=n-2-(c-b)
            # Coefficient of du wedge dv in the differential of J times dw.
            S=u**(b-1)*v**(n-c-1)
            J=S*v**(2-n)
            dwterm=sp.diff(J,u)*(-u/v**2)-sp.diff(J,v)/v
            assert sp.cancel(dwterm-(n-2-d)*S*v**(-n))==0
            assert n-1-d==c-b+1>=3
            seen+=1
    print("homogeneous correction and Wronskian cases:",seen)


def phases():
    r, a = sp.symbols("r a")
    # a=exp(-i phi). Write cos, i sin using this same Laurent parameter.
    cos=(a+1/a)/2
    isin=(1/a-a)/2
    A=cos*(r-1/r)/2-isin*((r+1/r)/2-1)
    assert sp.cancel(2*r*a*A-(r-1)*(1+r*a**2))==0
    y,z = sp.symbols("y z")
    x=(1-y)/(1+z*y)
    assert sp.cancel(-sp.diff(x,y)-(1+z)/(1+z*y)**2)==0
    assert sp.cancel(1-x-(1+z)*y/(1+z*y))==0
    assert sp.cancel(1+z*x-(1+z)/(1+z*y))==0
    print("radial factorization and three substitution identities verified")


factors()
exponent_jets()
wronskian()
phases()
