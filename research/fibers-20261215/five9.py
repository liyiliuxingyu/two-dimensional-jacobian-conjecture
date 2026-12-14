"""G120j. The two axes case after the ruling and bridge bounds."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

def rows(L,R,a,b):
    def B(v,w):
        return Q((a-min(v,w))*(b-1+max(v,w)),a+b-1)
    for s,t in product(range(1,5),repeat=2):
        if s+t>5:continue
        for x,y,u,v in product(range(5), repeat=4):
            if (s,x,y)>(t,u,v) or min(x+y,u+v)==0:continue
            if s*x+t*u!=L or s*y+t*v!=R:continue
            if s*min(1,x,y)*(x+y)+t*min(1,u,v)*(u+v)<2:continue
            V=[0]*x+[1]*y
            W=[0]*u+[1]*v
            def M(P,Q):
                return sum(B(i,j) for i in P for j in Q)
            for d,f,I in product(range(27), repeat=3):
                if (x+y==1 or x*y and gcd(x,y)==1) and 2*d!=(x-1)*(y-1):continue
                if (u+v==1 or u*v and gcd(u,v)==1) and 2*f!=(u-1)*(v-1):continue
                if min(x,y,u,v)==0:
                    if I:continue
                elif I<min(x*v,y*u) or x*v!=y*u and I!=min(x*v,y*u):continue
                h=2*d-2+6*(x+y)-t*I
                k=2*f-2+6*(u+v)-s*I
                if h%(s+1) or k%(t+1):continue
                h//=s+1
                k//=t+1
                if h*s*s+k*t*t+2*s*t*I!=26:continue
                A=M(V,V)-h
                if A>0 and A*(M(W,W)-k)>(M(V,W)-I)**2:
                    yield s,t,x,y,u,v,d,f,I,h,k

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    first=list(rows(2,4,Q(3),Q(1)))
    second=list(rows(3,3,Q(3,2),Q(3,2)))
    print('s t x y u v d f I h k')
    print('5a',first)
    print('5b',second)
    assert first==[(1,1,1,2,1,2,0,0,10,3,3)]
    assert second==[(1,1,1,1,2,2,0,0,10,0,6),(1,1,1,1,2,2,0,2,8,1,9)]
