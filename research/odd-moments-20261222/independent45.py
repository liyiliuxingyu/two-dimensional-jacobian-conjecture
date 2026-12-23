"""Clear all denominators over Z[u], without using Laurent-ring arithmetic."""
from flint import fmpz_poly as P
from sympy import symbols, cancel, rf
from math import comb
from cert45 import certificate

def check(r):
    f,_=certificate(r)
    u=P([0,1]);a=2*r+2;sg=2*r-3
    p=sum(b*u**(j-min(f)) for j,b in f.items());d=u**(-min(f))
    assert int(d(1))==1 and int(p(1))%(3**a)==0
    w=(3*r+1)*u-3*r
    def deriv(b,g):
        # r z (ds/dz)^(-1) (s/z) d/ dz
        return r*u*(u-1)*(b.derivative()*g-b*g.derivative()),w*g*g
    i,j=deriv(p,d)
    A,B=j,j-i
    assert int(B(1))%3
    v,h=sg*(u-1)*u**(3*r)*A,B
    for _ in range(2*r-1):
        v,h=deriv(v,h)
        v*=A
        h*=B
    assert int((d*h)(1))%3
    rem=p*h+sg*v*d
    assert all(int(x)%(3**a)==0 for x in rem)
    print('integral residual',r,'degree',rem.degree(),'modulus',3**a,
          'denominator at u=1 mod 3',int((d*h)(1))%3)

def symbolic():
    c,z=symbols('c z')
    for i in range(1,5):
        # interval shift from the central binomial in G1327a
        def ratio(k):
            if k>=0:return (-1)**k*rf(c-1-k,k)/rf(c,k)
            return (-1)**(-k)*rf(c+k,-k)/rf(c-1,-k)
        h=cancel(sum(ratio(i-d)*comb(2*i+1,d)*z**d for d in range(2*i+2))/(1-z))
        if i==1:assert cancel(h-(-(c-2)*(1-z)**2+6*z)/c)==0
        t=[None,3,3*(c+2)*(3*c-1)/(c*(c+1)),
           3*(9*c**3+45*c**2+24*c-20)/(c*(c+1)*(c+2)),
           27*(3*c**3+21*c**2+6*c-8)/(c*(c+1)*(c+2))][i]
        diff=cancel(h-z**i*t)
        num,den=diff.as_numer_denom()
        assert not den.has(z) and not num.as_poly(z).rem((z*z+z+1).as_poly(z))
        print('direct binomial ratio',i,'primitive order 3 checked')
if __name__=='__main__':
    symbolic()
    for r in (1,2):check(r)
