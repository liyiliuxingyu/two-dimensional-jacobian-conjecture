"""Only necessary arithmetic tests, not a feasibility test for the polynomial equations."""
from fractions import Fraction as F
from math import gcd

def trials(e,d,r):
    v=d-r
    assert 0<=v<r
    if 2*v>=r and (d,r)!=(3,2):return
    for a in range(1,e):
        if (e*r+1-d)%a:continue
        n=(e*r+1-d)//a
        if n<=2*d:break
        if (e*r+1)%d==0:continue
        x=F(2*e,2*a+1)
        lam=F(2*d,r)
        if x<=lam or n<=r*x:continue
        if not v:
            mu=n-1
            assert gcd(n,d)==1
        elif v==1:
            if n%r:continue
            mu=d*(n//r)+1
            assert not (e-1)%(n//r)
        else:
            lower=2*v+n+(v-1)*(lam-1)+v*(x-1)
            mu=int(lower)+1
        gain=r-2*d/x-mu*F(1,20)
        if gain<=0:continue
        assert x<21 and 2*a-1>=3
        if d==3 and v==1:assert n==14
        yield 2*a-1,n,mu,gain

if __name__=='__main__':
    for c in (24,30,32,38,42,44,48,54,60,62,68,72,74,80,84,90,98):
        e=2*c-2
        assert all(e%i for i in range(3,23))
        rows=[(d,r,*row) for d in range(2,13) for r in range(d//2+1,d+1)
              for row in trials(e,d,r)]
        print('c',c,'rows',len(rows),'by v',
              [sum(d-r==v for d,r,*_ in rows) for v in range(6)],
              'multiplicity-four',[(beta,n) for d,r,beta,n,*_ in rows if d==2])
        if c==24:
            for d,r,beta,n,mu,gain in rows:
                print('  d',d,'r',r,'beta',beta,'n',n,'mu_min',mu,'gain_max',gain)
    print('n in multiplicity-four is the t-order from G1729a.')
    assert [n for n in range(1,20,2) if 3*n*n-39*n+120<0]==[7]
    assert [n for n in range(1,33,2) if (n-24)*(3*n-80)<0]==[25]
    print('G1723b and G1733b small odd cases checked')
