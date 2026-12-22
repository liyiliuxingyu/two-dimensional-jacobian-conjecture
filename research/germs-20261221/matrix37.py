"""Laurent moments, their differential and two singular fibers, over Q."""
from functools import lru_cache
from math import prod
from sympy import symbols, Rational, Matrix, Poly, QQ, diff, expand, factor, resultant, binomial, groebner

v=symbols("v")


def setup(n,ps,qs):
    a=symbols("a0:"+str(n-1))
    p=v**n+sum(t*v**i for i,t in enumerate(a))

    @lru_cache(None)
    def power(l,i):
        # [v^i] p^(l/n) at infinity, via Euler's differential equation
        d=l-i
        if d<=0:
            return int(d==0)
        return expand(sum(((n+l)*j-n*d)*a[n-j]*power(l,i+j)
                          for j in range(2,min(n,d)+1))*Rational(1,n*d))
    point=dict(zip(a,ps))
    h={}
    for i in range(len(qs)-1,-n,-1):
        h[i]=(qs[i] if i>=0 else 0)-sum(c*expand(power(l,i)).subs(point)
               for l,c in h.items() if c and l>i and l!=0)
    def coeff(i):
        return expand(sum(c*power(l,i) for l,c in h.items() if c))
    mom=[coeff(-i-1) for i in range(n-1)]
    q=sum(coeff(i)*v**i for i in range(len(qs)))
    assert q.subs(point).expand()==sum(t*v**i for i,t in enumerate(qs))
    assert all(m.subs(point)==0 for m in mom)
    return a,p,q,mom,point


def inverse_pprime(n,a,maxd):
    b=[Rational(1,n)]
    for d in range(1,maxd+1):
        b.append(expand(-sum((n-j)*a[n-j]*b[d-j] for j in range(2,min(n-1,d)+1))/Rational(n)))
    return b


def audit(n,ps,qs):
    a,p,q,mom,point=setup(n,ps,qs)
    f,g=diff(p,v),diff(q,v)
    dm=Matrix(mom).jacobian(a)
    b=inverse_pprime(n,a,n+len(qs))
    for i in range(n-1):
        for j in range(n-1):
            def res(l):
                return b[l-n+2] if l>=n-2 else 0
            from_q=sum(g.expand().coeff(v,k)*res(i+j+k) for k in range(len(qs)))
            correction=-sum((k+1)*mom[k]*res(i+j-2-k) for k in range(i-1))
            assert expand(dm[i,j]-from_q-correction)==0
    det=expand(dm.det(method="domain-ge"))
    sign=(-1)**((n-1)*(n-2)//2)
    # Use the resultant with monic first entry of degree n-1.
    scaled=expand(Rational(sign,n**(n-1))*resultant(f/n,g,v))
    if (n-1)<len(qs)-2 and (n-1)*(len(qs)-2)%2:
        # Use multiplication directly to avoid different resultant conventions.
        scaled=expand(Rational(sign,n**(n-1))*Matrix(n-1,n-1,
             lambda i,j: (Poly(g*v**j,v)%Poly(f/n,v)).nth(i)).det(method="domain-ge"))
    assert (det-scaled).subs(point)==0
    if 2<n<=4:
        basis=groebner(mom[:-1],*a,order="grevlex",domain=QQ)
        assert basis.reduce(det-scaled)[1]==0
    elif n==2:
        assert det==scaled
    f0,g0=f.subs(point),g.subs(point)
    assert n-1-dm.subs(point).rank()==Poly(f0,v).gcd(Poly(g0,v)).degree()
    print("N",n,"Q degree",len(qs)-1,"nullity",n-1-dm.subs(point).rank())
    if n==3:
        print("  M =",*[factor(x) for x in mom])
        print("  det =",factor(det))
        assert factor(mom[0]).subs({a[0]:0})==0


audit(2,[0],[0,0,0,1,0,2])
audit(3,[0,-3],[0,0,Rational(-3,2),0,Rational(3,4)])
audit(4,[0,0,0],[0,0,0,0,0,0,1,1])
audit(5,[1,-4,1,0],[1,1,3,0,0,0,1])
audit(6,[0,-6,0,0,0],[0,0,-3,0,0,0,0,Rational(6,7)])
