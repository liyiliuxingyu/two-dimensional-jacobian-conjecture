"""G915--921. Exact checks of the ternary calculation, not a proof by sampling."""
from fractions import Fraction as Q
from math import factorial, comb, gcd
from sympy import primerange, symbols, expand, discriminant


def binrow(a,n):
    row=[Q(1)]
    for i in range(1,n+1):
        row.append(row[-1]*(a-i+1)/i)
    return row


def ordp(x,p):
    assert x
    y=0
    while x%p==0:
        x//=p
        y+=1
    return y


def check(r):
    n=3*r-1
    m=2*n+3
    a=Q(n,3)
    v=binrow(a,n+1)
    g=[v[i]*v[n+1-i] for i in range(n+2)]
    assert g==g[::-1] and g[0]
    assert gcd(n,n+3)==gcd(n,m)==1
    if n%2==0:
        for t in (2,-1,Q(1,2)):
            res=0
            for z in reversed(g):
                res=res*t+z
            assert res==0
        assert (Q(m,n)+ordp(n,2)).denominator==n
    for p in primerange(5,2*n+1):
        assert ordp(g[0].numerator,p)<n
        assert g[0].denominator%p
        if m%p==0:
            e=ordp(m,p)
            d=Q(n*e,n+3)
            assert d>Q(1,p-1) and d.numerator%n==0
    # Recover the coefficients of Q_r independently from the cubic expansion.
    out=[Q(0)]*(r+1)
    rising=Q(1)
    for s in range(r//2+1):
        i=r-2*s
        x=v[r+s]*comb(r+s,3*s)*(-3)**(3*s)/v[r]
        assert x==Q(factorial(r),factorial(i)*factorial(s))/rising
        out[i]=x*(-1)**s
        rising*=Q(2,3)+s
    return out

x,l=symbols("x l")
F=x*(x-1)*(x-l)
A=expand(F.subs(x,x+(1+l)/3)).coeff(x,1)
assert expand(27*A**3+(l*l-l+1)**3)==0
assert expand(discriminant(F,x)-l*l*(1-l)**2)==0
assert expand(discriminant(x**3-3*x+l,x)-27*(4-l*l))==0

def coeff(P,k):
    return P[k] if 0<=k<len(P) else Q(0)

P,R=[1],[0,1]
for r in range(1,151):
    S=check(r+1)
    for i in range(r+2):
        assert (3*r+1)*S[i]==((6*r+1)*coeff(R,i-1)-
              3*r*(coeff(P,i-2)+4*coeff(P,i)))
    P,R=R,S
print("G916 discriminants and normalized cubic coefficient checked")
print("G917 recurrence, G920 valuations and G921 parity checked r=2..151")
