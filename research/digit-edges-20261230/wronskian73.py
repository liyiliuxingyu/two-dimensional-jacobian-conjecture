"""Direct integer cross-derivative tests, without predicting the reduced coefficients."""
from fractions import Fraction as Q
from math import prod
from flint import fmpz_poly as Poly
from pathlib import Path
import sys
if __file__=="<stdin>":
    sys.path.insert(0,str(Path("research/digit-edges-20261230")))
from polygon73 import predicted


z=Poly([0,1])


def polynomial(n,u,t):
    m,e=divmod(n,2)
    a=[prod(1+2*(e+j) for j in range(m))]
    for i in range(m):
        q,r=divmod(2*a[-1]*(m-i)*(u+t*i),(i+1)*(1+2*(e+i)))
        assert not r
        a.append(q)
    return Poly(a)


def theta(f):
    return z*f.derivative()


def order(x,p):
    x=abs(int(x))
    assert x
    # For large valuations find a power block before exact unit extraction.
    v=0
    while x%(p**8)==0:
        x//=p**8
        v+=8
    while x%p==0:
        x//=p
        v+=1
    return v


def weight(f,p,s):
    a,b=s.numerator,s.denominator
    return min((a*j+b*order(c,p) for j,c in enumerate(f) if c),default=10**9)


def coeff_test(n,p,u,v,s0):
    t=p**s0
    m,e=divmod(n,2)
    c,d=divmod(n%p,2)
    h=p//2+d
    mid=m-c
    f,g=[polynomial(n,x,t) for x in (u,v)]
    assert f.gcd(g).degree()<=m%p or ((2*n+1)%p==0 and (u+v)%p==0)
    w=2*(1+t*z)*(theta(f)*g-f*theta(g))+(u-v)*z*f*g
    assert (1+t*z)*(2*theta(w)+(2*e-1)*w)+(u+v-t*(2*m+1+2*e))*z*w==(
        (u-v)*z*((2*n+1)+(u+v+2*t*m)*z)*f*g)
    w4=f*(theta(w)-(2*mid-h)*w)-3*w*(theta(f)-mid*f)
    one=two=special=0
    for s,step,_,_ in predicted(n,p):
        if step%p:
            continue
        a,b=s.numerator,s.denominator
        lower=2*weight(f,p,s)+weight(g,p,s)
        if 2*(b-h*a)<=a:
            assert (p,s,d)==(5,Q(3,10),1)
            w0=weight(w,p,s)
            assert w0==weight(f,p,s)+weight(g,p,s)+1
            assert w0==3*a+b*order(w[3],p)
            assert all(j in [3,13] for j,x in enumerate(w) if x and a*j+b*order(x,p)==w0)
            special+=1
        elif (2*n+1)%p:
            w5=(2*d+1)*w4-(1+h)*(2*(n%p)+1)*(u-v)*z*f*f*g
            assert weight(w4,p,s)==lower+a and weight(w5,p,s)>lower+a
            one+=1
        else:
            w5=(3+2*d)*w4-(2+h)*(u*u-v*v)*z*z*f*f*g
            assert weight(w5,p,s)>lower+2*a
            if (u+v)%p:
                assert weight(w4,p,s)==lower+2*a
                two+=1
    return (one,two,special)


def main():
    if not __debug__:
        raise RuntimeError("Python assertions required")
    for p in [5,7,11,13]:
        totals=[0,0,0]
        pairs=0
        for n in range(2,161):
            for u,v,s0 in [(1,2,1),(1,p-1,2),(2,3,1)]:
                result=coeff_test(n,p,u,v,s0)
                totals=[a+b for a,b in zip(totals,result)]
                pairs+=1
        print("Prime",p,"pairs",pairs,"first, second, exceptional",*totals)
    for n in (26,28,36,38,46,48,76,128):
        for v in range(2,5):
            assert coeff_test(n,5,1,v,1)[2]==1
    print("24 extra p=5 tests of slope 3/10")


if __name__=="__main__":
    main()
