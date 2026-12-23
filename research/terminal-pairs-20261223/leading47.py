"""Direct audit of the odd-moment recurrence, including higher p-adic precision."""
from math import comb, isqrt
from fractions import Fraction
from sympy import symbols, cancel, Rational, rf
from pole47 import lead

# Start again with the shifted beta moments, without any normalized small formulas.
c,x=symbols("c x")
def P(i):
    return sum(comb(2*i+1,2*j)*rf(Rational(1,2),j)*rf(c-Rational(1,2),i-j)*
               x**j/rf(c,i) for j in range(i+1))
def N(c,x):
    return (45*(c-1)*(2*c-3)*x*x+30*(c-1)*(2*c-3)*(2*c-1)*x
            -8*c**4+12*c**3+42*c*c-53*c+15)
u=2/c
a1=(2-1/c)*P(1)/6
a2=-((u-2)*a1*a1/2+(u-2)*(u-3)*P(1)*a1/6+
     (u-2)*(u-3)*(u-4)*P(2)/120)
assert cancel(720*c**5*(c+1)*a2-(c-1)*(2*c-1)*N(c,x))==0
assert cancel(N(c,Rational(1,3))+4*c*(2*c**3-13*c**2+17*c-8))==0
print("coefficients of the two beta moments and order-three specialization agree")

def binom(r,j):
    b=Fraction(1)
    for i in range(j):
        b=b*(r-i)/(i+1)
    return b

def exact(c,p,h):
    assert all(p%d for d in range(2,isqrt(p)+1))
    e=2*c-3
    assert e%h==0 and (p-1)%h==0
    w=p-c+1
    b=2*w+1
    t=c//w+1
    D=t*w
    assert c+1<D<p
    z0=next(v for v in range(2,p)
            if pow(v,h,p)==1 and all(pow(v,j,p)!=1 for j in range(1,h)))
    # Teichmueller representative one place beyond the needed accuracy.
    M=p**(D+2)
    z=pow(z0,p**(D+2),p*M)
    assert pow(z,h,p*M)==1
    def moment(i):
        # Move all x powers to a polynomial in R^2 and take one coefficient
        return sum((-1)**(e-j)*comb(e,j)*comb(2*i+1,c-1+i-j)*
                   z**(2*i+1-c+1-i+j)
                   for j in range(e+1) if 0<=c-1+i-j<=2*i+1)
    base=moment(0)
    assert base%p==0 and (base//p)%p!=0
    assert all(moment(i)%p==0 for i in range(w))
    assert (moment(w)-z**b+1)%p==0 and moment(w)%p!=0
    def loc(z):
        return z.numerator*pow(z.denominator,-1,M)%M
    # Use a much larger scale p^j than the claimed lower bound.
    # Recover every a_j from the complete system in Z/p^(D+2)Z.
    mu=[loc(Fraction(p**i*moment(i),base)) for i in range(D+1)]
    a=[1]
    def coeff(r,d):
        powers=[1]+[0]*d
        ans=0
        for s in range(d+1):
            ans+=powers[d]*loc(binom(r,s))
            powers=[sum(a[k]*powers[i-k] for k in range(1,min(i,len(a)-1)+1))%M
                    for i in range(d+1)]
        return ans%M
    for j in range(1,D+1):
        if j==c:
            a.append(0)
            continue
        u=Fraction(j,c)
        rhs=sum(mu[i]*loc(binom(u,2*i+1))*coeff(u-2*i-1,j-i) for i in range(j+1))
        a.append(-rhs*pow(loc(u*(u-1)),-1,M)%M)
    for j in range(1,D+1):
        assert a[j]%p**(j-j//w)==0
    vec=[(a[r*w]//p**(r*w-r))*pow(mu[w]//p**(w-1),-r,p)%p for r in range(t+1)]
    assert vec==lead(c,p)
    print("direct odd moments c p h p-adic digits, through row, residues:",c,p,h,D+2,D,vec)

for case in [(26,29,7),(34,41,5)]:
    exact(*case)

# Independent sieve and direct recurrence for each small case that needs it.
def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))
def check_row(c,p,A):
    assert prime(p)
    w=p-c+1
    b=2*w+1
    t=len(A)-1
    assert c+1<t*w<p and A[-1] and A[0]==1
    def poly(z,k):
        y=[1]+[0]*k
        for unused in range(z%p):
            y=[sum(y[i-j]*A[j] for j in range(i+1))%p for i in range(k+1)]
        return y[k]
    for r in range(1,t+1):
        u=w*r*pow(c,-1,p)%p
        assert u>1
        assert (u*poly(u-1,r)+comb(u,b)*poly(u-b,r-1))%p==0

extra=0
for c in range(97,1200):
    ps=[p for p in range(c+1,2*c-3) if prime(p)]
    def fast(p):
        a=pow(p,-1,c)
        U=(1+(c-a)*p)//c-1
        b=2*(p-c+1)+1
        return 2*p>3*c and U>=b>2*U%p
    if any(map(fast,ps)):
        continue
    p=next(p for p in reversed(ps) if lead(c,p))
    check_row(c,p,lead(c,p))
    extra+=1
print("direct polynomial multiplication for all fallback heights 97..1199",extra)
