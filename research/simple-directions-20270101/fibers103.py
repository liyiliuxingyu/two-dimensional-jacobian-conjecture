"""G6890--6907. Check the two-layer pole budget and finite projection in exact arithmetic."""
from fractions import Fraction as F
from math import gcd
import sympy as sp

cases=distances=minimal=0
for e in range(3,102,2):
    B=2*e+2
    t=e+2
    A0=B*t-2
    assert gcd(e,t)==gcd(t,2*t-2)==1
    assert gcd(2,e+2)==1
    for p in range(e,401,e):
        for q in range((e+1)//2,401,e):
            if gcd(p,q)!=1:
                continue
            theta=F(e,2*(p+q)-1)
            k=p*theta
            if k.denominator!=1:
                continue
            R=1+(p+q)*theta
            assert R+theta<t
            centers=[(1,1-t,0),(1,0,0),(2,R,theta)]
            counts=[e,e,1]
            for i,(m,r,h) in enumerate(centers):
                E=-A0+m*r
                for j,(a,s,g) in enumerate(centers):
                    if counts[j]==int(i==j):
                        continue
                    dist=t+int(0 in (i,j))
                    assert dist>max(r,s)
                    E+=a*dist*(counts[j]-int(i==j))
                    assert g+s-dist<h
                    distances+=1
                assert E==h
            assert (e+2)*(t+1)-2*t==t*(t-1)
            assert (e+2)*t-t*(t-1)==t
            m=2*p*q*theta
            assert m.denominator==1
            x=int(2*p*theta)
            y=int(2*q*theta)
            assert x+y<=e and 2*min(x,y)<=e-1
            for u,v,d in ((p,q,x),(q,p,y)):
                if d>(e-1)//2:
                    continue
                minimal+=1
                lower=2+u*(A0-2*B)-m-2*u
                upper=2*(d-1)*(u*B-1)
                assert lower>upper
                assert (2+u*(e*B-4-e))-(e-3)*(u*B-1)==u*(3*B-4-e)+e-1
            cases+=1
print("Integer pole candidates, distinct ordered disk types, small sides",
      cases,distances,minimal)
assert cases and minimal>=cases

# Independent finite truncation at infinity. For symmetric powers only
# finitely many coefficients at z=infinity enter the projected root.
z,w=sp.symbols("z w")
def positive(expr):
    at=sp.Integer(0)
    for term in sp.expand(expr).as_ordered_terms():
        if term.as_powers_dict().get(z,0)>=0:
            at+=term
    return sp.expand(at)
def split(expr,point):
    series=sp.series(expr,z,sp.oo,1).removeO()
    return positive(series),sp.cancel(expr-series).subs(z,point)
tests=0
for b1,b2 in [(w**3,w),(-w**4,w**2+1),(w**5+1,0)]:
    for j in range(5):
        for k in range(4):
            if j+k>5:
                continue
            a=3-j
            b=2-k
            term=(z-b1)**a*(z-b2)**b
            denominator=(z-b1)**max(0,-a)*(z-b2)**max(0,-b)
            numerator=(z-b1)**max(0,a)*(z-b2)**max(0,b)
            quotient=sp.div(numerator,denominator,z)[0]
            whole,proper=split(term,2)
            assert sp.expand(whole-quotient)==0
            assert sp.cancel((term-quotient).subs(z,2)-proper)==0
            tests+=1
print("Polynomial parts by division and by Laurent expansion",tests)
print("No claim that the integer data are realizable or that a generic curve is sampled.")
