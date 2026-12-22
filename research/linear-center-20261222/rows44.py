"""Audit the data for the interval [90,95] separately from the search."""
from pathlib import Path
from math import gcd
from fractions import Fraction as F
from ast import literal_eval

if not __debug__:
    raise RuntimeError("Enable assertions")

def interval():
    data=Path(__file__).with_name("extend.log").read_text(encoding="utf8")
    n=7
    for line in data.splitlines():
        if line.startswith("standard"):
            n=6
        if not line[:2].isdigit():
            continue
        t=line.split(" ",n)
        keys=list(map(int,t[:-1]))
        deg=keys[0]
        if deg<90 or deg>95:
            continue
        edges=literal_eval(t[-1])
        if n==7:
            _,A,B,p,q,b,a=keys
            m=q*B
        else:
            _,A,B,b,m,a=keys
            p,q=3,2
            assert m<2*B and m%b==0 and m*a%B==0
        assert m*(A+B)==deg*B
        assert a<=A and A-a<B+9
        assert A==a or (b==1 and gcd(B,edges[0][0])>1)
        yield deg,A,B,p,q,b,a,m,edges

def terminals(B,p,q,a,edges):
    d=g=B
    out=[]
    for e,r,k,l,mu in edges:
        W=r*d-k*a
        assert W*e==d*(r-k) and W>=r and gcd(k,r)==1
        assert d-l==k*sum(mu)
        g=gcd(g,*mu)
        for t in mu:
            J=t*(r-k)-W
            if J<0:
                continue
            assert J>t and (g==1 or gcd(J,t)==1)
            ratio=F(J,(p+q)*t-1)
            v,s=ratio.numerator,ratio.denominator
            assert gcd(s,(p+q)*v)==1 and (p%s==0 or q%s==0)
            assert (p*q*t*v)%s==0
            out.append((t,J,s,v,k,r))
        a-=r*sum(mu)
        d=l
    assert 0<=a<d
    return out

def route(A,B,p,q,a,ends):
    if B==6:
        assert A==24 and a==15 and gcd(6,4)==2
        return "G282b"
    if p==7 and ends==[(4,5,7,1,1,3)]*len(ends) and a==3*B-3:
        assert B>=6 and B-4*len(ends)>0
        return "G1623"
    if (p,q)==(5,2):
        assert ends==[(3,12,5,3,2,9)] and (A,B)==(36,9)
        assert all(not(12<=j<=18-d and d>=3+2*((84-5*j+13)//14))
                   for d in range(5,9) for j in range(12,14))
        return "G1624"
    assert len(ends)==1
    t,J,s,v,k,r=ends[0]
    if (p,q)!=(3,2):
        assert t*q==p+1 and s==p and v==1 and k==1
        assert A>2*B and q*B-(p+1)-2>=0
        if a<A:
            assert p+q+1<r*s
        if a==36:
            assert 16*6<=(p+q+1)*27
        return "G1629"
    if t==9:
        assert (A,B,J,s,v,k,r)==(56,14,22,2,1,1,5)
        return "G1619"
    if k==3:
        assert t==3 and s==2 and v==1 and A>2*B
        return "G1621"
    assert t in (8,11) and s==3 and v==k==1
    if A>3*B:
        return "G1620"
    assert A==3*B-3 and r==3 and t==8
    return {12:"G1546",15:"G1627"}[B]

if __name__=="__main__":
    seen=[]
    for deg,A,B,p,q,b,a,m,edges in interval():
        ends=terminals(B,p,q,a,edges)
        proof=route(A,B,p,q,a,ends)
        print(deg,A,B,p,q,b,a,m,ends,proof)
        seen.append(proof)
    assert len(seen)==18
    print("matched all 18 rows to the terminal parameters used in the text")
