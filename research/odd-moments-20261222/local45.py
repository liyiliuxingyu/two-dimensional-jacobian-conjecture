"""Exact local tests: split roots with small length, and a sharp jet cutoff."""
import sympy as sp
from math import comb
from fractions import Fraction as F

s,y=sp.symbols('s y')
def jac(a,b):
    return sp.expand(a.diff(s)*b.diff(y)-a.diff(y)*b.diff(s))
def split(m,e):
    a=y**m+s*y
    b=sp.expand(sum((-1)**i*sp.Rational(comb(e-1,i),m*i-e+1)
                    *(y**(m-1)+s)**(e-1-i)*y**((m-1)*i) for i in range(e)))
    assert jac(a,b)==s**(e-1)
    q=b.subs(s,0)
    assert q and sp.degree(q,y)==(m-1)*(e-1)
    p=a.subs(s,0)
    r=q
    for j in range(1,e):
        r=sp.cancel(r.diff(y)/p.diff(y))
        val=(m-1)*(e-1)-j*m
        assert sp.cancel(r/y**val).is_Rational and r!=0
        if e%2==0 and j==e//2-1:assert val>=0
    res=sp.resultant(a.diff(y),b.diff(y),y)
    v=(m-1)*(e-1)-1
    assert sp.cancel(res/s**v).is_Rational and res!=0
    print('split',m,e,'first',F(m,m-1),'Delta',v,'pole',e-1)

def rank_one(m,e):
    a=s+y**m
    b=sp.expand(sum((-1)**i*sp.Rational(comb(e-1,i),m*i+1)
                    *a**(e-1-i)*y**(m*i+1) for i in range(e)))
    assert jac(a,b)==s**(e-1)
    tangent=b.subs(s,0)
    normal=b
    for j in range(1,e+1):
        tangent=sp.cancel(tangent.diff(y)/(m*y**(m-1)))
        normal=normal.diff(s)
        delta=sp.cancel(tangent-normal.subs(s,0))
        if j<e:assert not delta
        else:assert delta==sp.factorial(e-1)/(m*y**(m-1))
    print('unramified projection',m,e,'first difference',j,delta)

if __name__=='__main__':
    for m,e in ((3,5),(4,6),(5,7),(8,4),(9,12),(13,8),(20,6)):
        split(m,e)
    for m,e in ((2,4),(3,5),(6,8),(7,10)):rank_one(m,e)
