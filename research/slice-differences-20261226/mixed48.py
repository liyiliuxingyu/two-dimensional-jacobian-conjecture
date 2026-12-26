"""G1995-97. Check the finite arithmetic after the shape reductions."""
from math import gcd
from itertools import combinations, product


def scaled(e,t,v):
    # u m' = (divisor+1)/(t+v)
    return sorted({(k+1)//(t+v) for a in (e*t,e*v)
                   for k in range(1,a+1) if a%k==0 and (k+1)%(t+v)==0})


def primary():
    found = []
    for e in (6,7,8):
        for r,n in combinations(range(2,e),2):
            if r+n>=e or n%r==0:
                continue
            g = gcd(r,n)
            ms = [u//g for u in scaled(e,r//g,n//g) if u%g==0]
            print("primary", e,r,n,ms)
            if len(ms)>1:
                found.append((e,r,n,ms))
    assert found==[(6,2,3,[1,2]),(8,2,3,[1,5])]


def delayed():
    rows = []
    for e,t,v in [(6,2,3),(7,2,3),(8,3,4),(8,2,5),(8,2,3)]:
        values = scaled(e,t,v)
        print("scaled",e,t,v,values)
        for entry in values:
            for u in range(2,entry+1):
                if entry%u:
                    continue
                prior = entry//u
                if e==6:
                    assert u<3
                    continue
                if e==8 and (t,v)!=(2,3):
                    assert prior==1
                    continue
                assert prior==1
                bound = 6 if e==7 else 15
                for m in range(2,bound+1):
                    if bound%m:
                        continue
                    p=m*u
                    if e==7:
                        if p<4 or p==6:
                            continue
                        n2=5*u-6//m
                    else:
                        if p<7 or p%2==0 or p==15:
                            continue
                        n2=6*u-15//m
                    assert gcd(u,n2)==1
                    rows.append((e,2*u,3*u,n2,m))
    assert rows==[(7,6,9,13,3),(7,6,9,14,6),(8,10,15,27,5),(8,10,15,29,15)]
    print("delayed",rows)


def fibers():
    n=0
    for k,h,b in product([2,3,5,6,15],range(2,16),range(1,100)):
        f=h*(1+(k-1)*b)
        a=h+(h*(k-1)-k)*b
        assert a>0 and f==a+k*b and f-1==(k-1)*b+f-f//h
        n+=1
    print("fiber arithmetic",n)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    primary()
    delayed()
    fibers()
