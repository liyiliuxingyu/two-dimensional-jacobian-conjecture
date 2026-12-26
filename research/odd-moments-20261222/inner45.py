"""Exact second-stage tests for the center in G1736--G1738."""
from fractions import Fraction as F
from math import gcd
from squares45 import trials

def final(e,d,r,beta,n):
    v=d-r
    a=(beta+1)//2
    assert a*n==e*r+1-d
    assert n>2*d and beta%2
    x=F(2*e,2*a+1)
    if v==0:
        return n-1,F(0)
    w=F(e-2*a-1,v*(2*a+1)-1)
    p,q=w.numerator,w.denominator
    assert w>F(1,r)
    assert gcd(v,q)==1
    assert v*(2*a+1)*(q+v*p)==v*(q*e+p)
    if (2*v)%q>1 or (beta*v)%q>1:return
    if q>2:
        assert (2*v-1)%q==0 and beta%q==0
    if v%2:assert q==2
    else:assert q%2==1
    mu=2*v+n+(2*v-1)*(1+2*v*w)
    assert mu.denominator==1
    if r<=2*d/x+mu/20:return
    return int(mu),w

def rows(c,limit):
    old=[];new=[]
    e=2*c-2
    for d in range(2,limit+1):
        for r in range(d//2+1,d+1):
            for beta,n,low,gain in trials(e,d,r):
                old.append((d,r,beta,n))
                out=final(e,d,r,beta,n)
                if out is None:continue
                mu,w=out
                assert mu>=low
                if d-r<=1:assert mu==low
                new.append((d,r,beta,n,mu,w))
    return old,new

if __name__=='__main__':
    for c in (24,30,32,38,42,44,48,54,60,62,68,72,74,80,84,90,98):
        a,b=rows(c,12)
        print(c,len(a),len(b),'v>=2',[(d,d-r,be,n,mu,str(w)) for d,r,be,n,mu,w in b if d-r>=2])
        if c==24:
            assert len(a)==36 and len(b)==35
            assert set(a)-{r[:4] for r in b}=={(11,9,7,101)}
    print('c=24 rejected center',F(46-9,2*9-1))
    # Check one arithmetic survivor outside the small table.
    rows58=tuple(trials(58,22,20))
    assert any(beta==33 and n==67 for beta,n,_,_ in rows58)
    assert final(58,22,20,33,67)==(78,F(1,3))
    print('outside table c d r beta n',30,22,20,33,67,'mu',78,'slope',F(1,3))
    print('m<=24 only, necessary tests with primality assumptions on c-1')
