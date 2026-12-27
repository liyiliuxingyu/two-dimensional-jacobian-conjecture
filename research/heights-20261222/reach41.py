"""G1438--1440. Two relaxations under a total degree cap, no bound on p."""
from math import gcd
from limit41 import chains, by_level, permitted

def parameters(B, bound):
    for b in range(1,B):
        if B%b:continue
        for A in range(B+9,bound-B+1):
            if A*b%B:continue
            L=A*b//B-b
            if L<2 or (L==2 and b!=1):continue
            yield A,b

def options(A,B,b,cap):
    for a,path in chains(B):
        if a>A or a<B+9 or path[0][0]%b:continue
        if a<A and (b!=1 or gcd(B,path[0][0])==1):continue
        if by_level(B,cap,path):
            yield a,path

def short(B):
    for A,b in parameters(B,27):
        for a,path in options(A,B,b,2*B):
            d=B
            for h,r,k,L,ms in path:
                W=d*(r-k)//h
                if any(m*(r-k)-W<3 for m in ms if m*h>d):break
                d=L
            else:
                yield A,B,b,a,path

def strict(B):
    for A,b in parameters(B,55):
        for m in range(max(12,B+2),2*B):
            if m%b or (A+B)*m>55*B:continue
            assert (A+B)*m%B==0
            for a,path in options(A,B,b,m):
                if not permitted(B,m,path):continue
                # G1427: coefficient of largest nonintegral exponent.
                if m>B+path[0][0] and any(m*t%B for t in path[0][4]):
                    continue
                yield A,B,b,m,(A+B)*m//B,a,path

if __name__=='__main__':
    for B in range(7,10):
        rows=list(short(B))
        print("q=2, A+B<=27, B",B,"survivors",len(rows))
        assert not rows
    kept=[]
    for B in range(6,21):
        rows=list(strict(B))
        print("3:2, total<=55, B",B,"survivors",len(rows))
        kept+=rows
    for item in kept:print(item)
    assert kept==[
        (21,7,1,12,48,21,((5,7,2,1,(2,1)),)),
        (24,8,1,12,48,24,((3,4,1,2,(4,2)),)),
        (24,8,1,12,48,24,((3,4,1,2,(6,)),)),
        (24,9,3,15,55,24,((6,3,1,1,(8,)),))]
