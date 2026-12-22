"""Forward search under a total degree bound. Compare with limit41's reverse search."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent / "heights-20261222"))
from height41 import terminal, allow, partitions
from edges41 import next_nodes


@lru_cache(None)
def walk(a, d, g, previous=F(0)):
    if a-d < 8 or g<=1:
        return ()
    rows = []
    for h in range(2,d):
        if g*h%d:
            continue
        slope = F(d*(h-1),h*a-d)
        k,r = slope.numerator,slope.denominator
        W = r*d-k*a
        if slope<=previous or W<r or (h-1)%k:
            continue
        assert 0<slope<1 and h*W==d*(r-k)
        for total in range(1,1+min(a//r,(d-1)//k)):
            L,x = d-k*total,a-r*total
            if L*h==d or (x and x<L and x+2>L):
                continue
            assert (x>L)==(L*h>d)
            for ms in partitions(total,total):
                if k*len(ms)+1>h or any(m*h==d for m in ms):
                    continue
                ng = gcd(g,*ms)
                if not ng*h%d:
                    continue
                high = [(m,(r-k)*m-W,r-k,ng) for m in ms if m*h>d]
                if (x<L and not high) or any(j<3 for m,j,w,t in high):
                    continue
                tails = [()] if x<L else walk(x,L,ng,slope)
                for rest in tails:
                    rows.append(((h,r,k,L,ms),)+rest)
    return tuple(rows)


def roots(B,path):
    d = g = B
    for h,r,k,L,ms in path:
        W = d*(r-k)//h
        g = gcd(g,*ms)
        for m in ms:
            if m*h>d:
                yield m,m*(r-k)-W,r-k,g,F(h,d)
        d = L


def valid(B,path,p,q,alpha=None):
    d = B
    for h,r,k,L,ms in path:
        beta = F(h,d)
        if alpha and (beta>alpha or (beta<alpha and any((alpha*m).denominator!=1 for m in ms))):
            return False
        d = L
    for m,j,w,g,beta in roots(B,path):
        if terminal(m,j,w,p,q):
            continue
        if g==1 or not allow(m,j,w,p,q):
            return False
        if alpha and not any(beta<F(i,g)<=alpha for i in range(1,g)):
            return False
    return True


def parameters(B,top):
    for b in range(1,B):
        if B%b:
            continue
        for A in range(B+9,top+1):
            L,r = divmod((A-B)*b,B)
            if r or L<2 or (L==2 and b>1):
                continue
            for a in ([A] if b>1 else range(B+9,A+1)):
                for path in walk(a,B,B):
                    h = path[0][0]
                    if h%b or a*h%B or (a<A and gcd(h,B)==1):
                        continue
                    yield A,b,a,path


def small(cap):
    for q in range(2,cap//21+1):
        for B in range(8 if q==2 else 6,(cap//q-9)//2+1):
            for A,b,a,path in parameters(B,cap//q-B):
                for p in range(q+1, min(q*j for m,j,w,g,s in roots(B,path))):
                    if gcd(p,q)>1 or (p==3 and B<10):
                        continue
                    if valid(B,path,p,q):
                        yield (A+B)*q,A,B,p,q,b,a,path


def strict(cap):
    for B in range(10,cap//2):
        top = cap*B//max(16,B+2)-B
        for A,b,a,path in parameters(B,top):
            for m in range(max(16,B+2),2*B):
                if m%b or a*m%B or (A+B)*m>cap*B:
                    continue
                alpha = F(m-B,B)
                if valid(B,path,3,2,alpha):
                    yield (A+B)*m//B,A,B,b,m,a,path


if __name__=="__main__":
    gen, sp = sorted(small(71)), sorted(strict(71))
    for name,rows in [("q(A+B)",gen),("m(A+B)/B",sp)]:
        print(name,"at most 71",len(rows))
        for t in rows:
            print(*t)
    assert gen == [
        (60,21,9,13,2,3,21,((3,3,1,2,(7,)),)),
        (63,15,6,7,3,2,15,((4,3,1,1,(5,)),)),
        (63,15,6,11,3,2,15,((4,3,1,1,(4,1)),)),
        (64,24,8,7,2,1,24,((3,4,1,2,(6,)),)),
        (66,24,9,7,2,3,24,((6,3,1,1,(4,1,1,1,1)),)),
        (66,24,9,7,2,3,24,((6,3,1,1,(4,4)),)),
    ]
    assert sp == [(64,36,12,1,16,36,((3,4,1,3,(9,)),))]
    print("Possible internal nodes (ell,f,D,T) before their child test")
    nodes = [u for u in next_nodes(6,10,3) if 2*u[0]%6==0 and u[0]<54]
    assert nodes == [(3,2,F(5,2),F(5)), (21,4,F(7,4),F(1,2))]
    for row in nodes:
        print(*row)
    print("Local order at a 24-fold high root with t groups of size four")
    for t in [1,2]:
        rows = []
        for d in range(9):
            for a in range(4,7):
                k = max(0,(40-7*a+4)//5)
                if (a < 6 and d < 9-4*t+t*k) or 3*a+d>18:
                    continue
                rows.append((d,a))
        print(t,rows)
        assert rows == [(0,6)]+([(3,5)] if t==2 else [])
    print("All exact checks passed.")
