"""Check coefficient identities in G380-392, with independent finite examples."""
import sympy as sy
from itertools import combinations
from math import comb
from fractions import Fraction as F


def symbolic():
    M,s,t,k,e,l,a,b,u,h,d,D,delta,omega,c,r,n = sy.symbols(
        "M s t k e l a b u h d D delta omega c r n")
    checks = []

    def equal(left, right):
        assert sy.cancel(left-right) == 0
        checks.append(1)
    ff = lambda x: x*(x-1)
    D = (M-1)*(M-2)
    t = M-s
    d = ff(s)/ff(t)
    rho = D/(ff(s)*ff(t))
    K = ff(a)/ff(s)-2*a*(s-a)/(s*t)+ff(s-a)/ff(t)
    equal(K, 1+(d-1)*(s-a)/s-rho*a*(s-a))
    equal(ff(a)/2-(s-1)**2*a/(M-2)+ff(s)**2/(2*D), ff(s)*ff(t)*K/(2*D))
    equal((2*delta-h)+(d-1)*(2*delta-b/s)-rho*omega,
          -d*(h/d-2*delta+(1-1/d)*b/s+rho*omega/d))

    mu = sy.Symbol("mu")
    K0 = r*n
    upper = K0*ff(s)*s*(mu-s)/ff(mu)
    equal(K0*((s-1)*s**2/mu-ff(s)**2/ff(mu)), upper)
    equal(upper.subs({s:e,mu:n,n:(e-1)*r+1},simultaneous=True).subs(n,(e-1)*r+1),
          e**2*(e-1)*(r-1))
    U = K0*s**2/mu
    L = (1+2*(s-1)**2/(mu-2))*U-ff(s)**2*K0/((mu-1)*(mu-2))
    equal(s*U-L,upper)
    equal(e**2*r*n-(r+n-1)*((e-1)*(r+n)+1),
          ((e-1)*r+1-n)*((e-1)*n+1-r))

    s = k*e
    t = M-s
    theta = (e-1)/(s-1)
    r2 = s*(e-1)*(1-theta)/2
    z2 = ff(s)*ff(t)/(2*D)
    b2 = ff(s)**2/(2*D)
    lam = (k*(1-2*theta)+k**2*theta**2)/2
    u = (s-e)/((s-1)*(e-1))
    beta = D/(s-1)**2
    cross = k*(k-1)/(2*(s-1))
    equal(z2*ff(s)/ff(t), b2)
    equal(k*ff(l)/2-theta*ff(k*l)/2, -cross*l*(e-l))
    equal((1-2*theta)*k*ff(l)/2+theta**2*ff(k*l)/2,
          r2*l/e-lam*l*(e-l))
    equal(lam*e**2, r2*(1+u))
    equal(cross**2*e**4, b2*r2*beta*u/s)
    equal(s**2*D/ff(s)**2, beta)
    s = 2*k
    t = M-s
    alpha = (1-1/(s-1))/4-k/t+ff(k)/ff(t)
    d = ff(s)/ff(t)
    beta = D/(s-1)**2
    u = (s-2)/(s-1)
    equal(d*beta, 2+2*d-4*alpha)
    equal(d*beta*u/s, 4*(1/t+alpha/(s-1)))
    print("rational function identities", len(checks))


def principal():
    x,y,z,t=sy.symbols("x y z t")
    # C4: two Puiseux pairs, compute directly in the source.
    p=x*y
    q=y**2/2+x**3*y-x**6/6+x*y**2+sy.Rational(2,3)*x**4*y-x**7/7
    assert sy.expand(p.diff(x)*q.diff(y)-p.diff(y)*q.diff(x)-
                     (y-x**3)**2*(1+x))==0
    assert p.subs(y,x**3)==x**4
    assert sy.expand(q.subs(y,x**3))==sy.Rational(4,3)*x**6+sy.Rational(32,21)*x**7
    order=lambda v: min(i[0] for i,c in sy.Poly(v,x).terms() if c)
    # Intersection against x*y=0 is the sum of the two orders.
    mu=order(q.subs(y,0))+order(q.subs(x,0).subs(y,x))
    assert mu==8
    # First three blowups and the remaining tangency.
    a=sy.Rational(4,3)+sy.Rational(32,21)*x
    w=x**2*a
    u=x**2/a
    assert sy.cancel(u*w-x**4)==0
    assert order(sy.together(u/w-(1/a.subs(x,0)**2)).as_numer_denom()[0])==1
    b=(4,2,2,1,1)
    K=sum(i*i for i in b)
    L=sum(b)
    m=3
    U=m*L
    ll=(1+F(2*(m-1)**2,mu-2))*U-F((m*(m-1))**2*K,(mu-1)*(mu-2))
    assert (K,L)==(26,10) and F(m*K,L)==F(39,5)<mu
    assert m*U-ll==F(296,7)<(m-1)*m*(K-L)
    print("C4 multiplicities", b, "mu", mu, "bound", F(m*K,L),
          "Omega bounds", m*U-ll, (m-1)*m*(K-L))

    for r in range(2,12):
        # G323c, first local rank zero model.
        p=y*y+x**r
        q=x*y*y/2+sy.Rational(r,2*(r+1))*x**(r+1)
        assert sy.expand(p.diff(y)*q.diff(x)-p.diff(x)*q.diff(y))==y**3
        assert sy.rem(q,p,y)==-x**(r+1)/(2*(r+1))
        assert F(4*r*(r+1),r+r+1-1)==2*(r+1)
    print("G323c rank zero tests",10)


def average():
    count=0
    for n in range(3,13):
        for e in range(2,n):
            if (n-1)%(e-1):
                continue
            r=(n-1)//(e-1)
            first=set(range(e))
            total=second=0
            for B in combinations(range(n),e):
                a=len(first.intersection(B))
                total+=e-a
                second+=a*(e-a)
                count+=1
            assert F(total*r*n,comb(n,e))==e*(r-1)*(n-1)
            assert F(second*r*n,comb(n,e))==e**2*(n-e)
    print("uniform supports with a fixed first set",count)


if __name__=="__main__":
    assert __debug__
    symbolic()
    principal()
    average()
