"""Compare the two sides of (1032) using independent expansions.
Use rational polynomials in t, truncated only AFTER bounding the t-powers.
"""
from fractions import Fraction as Q
from math import comb
from flint import fmpq_poly as Poly, fmpq


def rat(x):
    return fmpq(x.numerator, x.denominator)


t=Poly([0,1])
one=Poly([1])


def cut(p,k):
    return Poly(p.coeffs()[:k+1])


def mul(a,b,h,k):
    # Coefficient lists in a second variable X
    out=[Poly([]) for _ in range(min(h+1,len(a)+len(b)-1))]
    for i,ai in enumerate(a[:h+1]):
        for j,bj in enumerate(b[:h+1-i]):
            out[i+j]=cut(out[i+j]+ai*bj,k)
    return out


def roots_polynomial(roots,h,k,reverse,offset=0):
    ans=[one]
    for root in roots:
        linear=[offset-root,one]
        ans=mul(ans,linear[::-1] if reverse else linear,h,k)
    return ans


def at_infinity(roots,alpha,h,k):
    f=roots_polynomial(roots,h,k,True)
    p=[one]
    for j in range(1,h+1):
        a=Poly([])
        for i in range(1,min(j+1,len(f))):
            a+=rat(((alpha+1)*i-j)/j)*f[i]*p[j-i]
        p.append(cut(a,k))
    return p


def taylor(roots,alpha,c,u,h,k):
    # G(u+X)^alpha at another center, expanded by ordinary binomial sums.
    w=roots_polynomial(roots,h,k,False,u)
    d=len(roots)*alpha
    assert d.denominator==1 and u!=c
    w=[p/(u-c)**len(roots) for p in w]
    w[0]-=1
    power=[one]
    result=[Poly([]) for _ in range(h+1)]
    factor=Q((u-c)**int(d))
    for j in range(k+h+1):
        for m,term in enumerate(power):
            result[m]+=rat(factor)*term
        factor*=(alpha-j)/(j+1)
        power=mul(power,w,h,k)
        if not any(power):
            break
    return result


def check(groups,alpha,k):
    # groups are (center, t-exponent, list of internal roots).
    actual=[[t**d*root+u for root in inside] for u,d,inside in groups]
    roots=sum(actual,[])
    n=len(roots)
    m=n*alpha
    assert m.denominator==1
    m=int(m)
    direct=at_infinity(roots,alpha,m+n,k)
    transported=[Poly([]) for _ in range(n-1)]
    for i,(u,delta,inside) in enumerate(groups):
        r=len(inside)*alpha
        assert r.denominator==1
        r=int(r)
        maxl=k//delta-r-1
        if maxl<0:
            continue
        internal=at_infinity(inside,alpha,r+1+maxl,k)
        exterior=[one]
        for j,(c,_,_) in enumerate(groups):
            if j!=i:
                term=taylor(actual[j],alpha,c,u,maxl,k)
                exterior=mul(exterior,term,maxl,k)
        poly=exterior
        for h in range(n-1):
            for l,value in enumerate(poly):
                j=r+l+1
                transported[h]+=cut(value*internal[j]*t**(delta*j),k)
            poly=mul(poly,[Poly([u]),one],maxl,k)
    assert transported==direct[m+1:m+n]
    assert any(transported)
    print("groups",[(u,d,len(w)) for u,d,w in groups],
          "alpha",alpha,"t through",k,"moments",n-1,
          "nonzero coefficients",sum(sum(bool(a) for a in val.coeffs()) for val in transported))


a=[one+t,-one-t]
b=[2*one+3*t,2*one-3*t,-2*one+t**2,-2*one-t**2]
c=[3*one+t,-one-t,-2*one]
check([(-2,1,a),(1,2,b)],Q(1,2),18)
check([(-2,1,a),(1,2,b)],Q(7,2),24)
check([(-1,2,b),(1,1,b)],Q(5,4),24)
check([(-3,2,c),(1,1,c),(2,3,c)],Q(4,3),21)
check([(-4,1,a),(0,2,b),(4,1,a)],Q(3,2),19)
