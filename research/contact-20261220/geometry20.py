"""Exact cross-checks for G317--324, including explicit finite germs."""
from math import comb
from fractions import Fraction
from itertools import product, permutations
import sympy as sy

if not __debug__:
    raise RuntimeError("Enable assertions")


def parameters():
    d,n,i,r=sy.symbols('d n i r')
    j=n+1-i
    N=d*(n+1)+2
    m=N-d
    for f in (0,1):
        a=m*i-f
        b=m*j-1+f
        p=a*r+i
        q=b*r+j
        assert sy.expand(a+b-1-N*n)==0
        assert sy.expand(a*q-b*p-(i if not f else -j))==0
        assert sy.expand(m-2-d*n)==0
    N,p,q=sy.symbols("N p q")
    self_contact=(N*p-N)*N*q+(N-1)*(N-1-N*p)-(N*p-1)
    other=(p-1)*N*q+N-1-N*p
    assert sy.expand(other-N*(p-1)*(q-1)+1)==0
    assert sy.expand(self_contact-N*other+N-2)==0
    m=sy.symbols("m")
    D=m*((m-1)*r+1)-3
    form=m*(m-1)*((m-1)*(3*m-4)*r**2-(2*m-5)*r-1)
    got=self_contact.subs({N:2*m-2,p:m*r+1,q:(m-1)*r+1})-D*(D+1)
    assert sy.expand(form-got)==0
    print("G324 non-diagonal lower bound",sy.factor(got))
    print("G317 G319 both degree cases and two resultant identities")
    for N,n in product(range(4,23),range(1,12)):
        value=sum(Fraction(comb(n,s)*(-1)**s,N*s+1) for s in range(n+1))
        form=Fraction(1)
        for s in range(1,n+1):
            form*=Fraction(N*s,N*s+1)
        assert form==value>0
    print("G319 exact binomial/product samples",19*11)


def compose(a,b):
    return tuple(a[t] for t in b)


def cycle(M,x):
    a=list(range(M))
    for i,j in zip(x,x[1:]+x[:1]):
        a[i]=j
    return tuple(a)


def commutators():
    total=0
    for e in range(2,7):
        m=2*e-1
        p=tuple(range(e))
        a=cycle(m,p)
        ai=cycle(m,p[::-1])
        for tail in permutations(range(e,m)):
            q=(0,)+tail
            b=cycle(m,q)
            bi=cycle(m,q[::-1])
            assert compose(compose(a,b),compose(ai,bi))==cycle(m,(0,a[0],b[0]))
            total+=1
    print("G320 intersecting cycle commutator samples",total)


def germs():
    t,u,a,s,l=sy.symbols("t u a s l")
    # With t^s abstracted as v, apply t*d/dt to avoid rational powers.
    v=sy.symbols("v")
    x=u**2/2-3*a*v*u/(2*(s+1))+(3*a**2+2*s)*v**2/(2*(2*s+1))
    def dx(x):
        return x+s*v*x.diff(v)
    J=2*u*dx(x)-2*s*v**2*x.diff(u)
    error=sy.cancel(J-(u-a*v)**3)
    assert sy.cancel(error-a*v**3*(a**2+3*s/(s+1)))==0
    dd=sy.cancel(x.subs(u,a*v).subs(a**2,-3*s/(s+1))/v**2)
    assert sy.cancel(dd+s*(2*s-1)**2/(2*(s+1)**2*(2*s+1)))==0
    print("G323 second repeated-line coefficient",sy.factor(dd))
    A=u**2/2+l*v/(2*(l+1))
    assert sy.cancel(2*u*(A+l*v*A.diff(v))-l*v*A.diff(u)-u**3)==0
    for ell in range(3,23):
        Y=u**2+t**ell
        X=t*u**2/2+ell*t**(ell+1)/(2*(ell+1))
        assert sy.expand(X.diff(t)*Y.diff(u)-X.diff(u)*Y.diff(t))==u**3
        if not ell%2:
            h=ell//2
            B=t*x.subs({v:t**h,s:h})
            R=(B.diff(t)*Y.diff(u)-B.diff(u)*Y.diff(t)-(u-a*t**h)**3)
            assert not sy.rem(sy.expand(R),a**2+sy.Rational(3*h,h+1),a)
    print("G323 direct Jacobian checks, first type 20 second type 10")
    for k in (1,*range(3,14)):
        X=sum(comb(3,i)*(-1)**(3-i)*t**(k*(3-i))*u**i/(3*k-(k+1)*i)
              for i in range(4))
        assert sy.expand(t*X.diff(t)-u*X.diff(u)-(u-t**k)**3)==0
        assert sy.degree(X.subs(u,t**k),t)==3*k
    print("G323 distinct tangents, k=1 and 3..13")


if __name__=='__main__':
    parameters()
    commutators()
    germs()
