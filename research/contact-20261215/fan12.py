"""G178-179. Include all transverse indices in the K=0 allocations."""
from sympy import Matrix
from math import lcm
from fractions import Fraction as Q
from math import gcd
def chain(r,s):
    if r==1:return []
    a,b=r,pow(s,-1,r)
    L=[]
    while b:
        n=-(-a//b)
        L.append(-n)
        a,b=b,n*b-a
    return L
def part(u,p,q):
    assert all(q%i==0 for i in u)
    return [chain(q//i,p) for i in u if q!=i]
def pair(v):
    a,b,c=Q(0),Q(0),Q(0)
    for m in v[::-1]:
        z=m-a
        a,b,c=1/z,(-2-m-b)/z,c+(-2-m-b)**2/z
    return a,b,c
def calc(p,q,aa,bb):
    arms=part(aa,p,q)+part(bb,q,p)
    d=Q(sum(aa),p*q)
    s=d+sum(pair(v)[0] for v in arms)
    assert s.denominator==1
    k=-2-s-sum(pair(v)[1] for v in arms)
    return d,int(s),k,sum(map(len,arms)),sum(pair(v)[2] for v in arms),arms
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'seven-20261215'))
from fifth10 import prev,details

def reduce_to(weights,steps):
    for number in steps:
        i=number-1
        assert weights[i]==-1
        weights=[x+int(abs(i-j)==1) for j,x in enumerate(weights) if i!=j]
    return weights

targets={
    (21,2):([4,3,2,1],[2]),
    (21,5):([2,1,1,2,2],[1]),
    (55,1):([3,2],[-2,0,-2]),
    (55,3):([2,3,2],[-1,0,-2]),
    (55,5):([2,2,3,2],[0,0,-2]),
    (55,7):([2,2,1,3,3,3],[0,0]),
}
seen=set()
twisted=set()
rows=sorted(prev.coarse(5))
counts={}
for k,r in enumerate(rows,1):
    for z,s,g0,K in details(5,r):
        if K: continue
        p,q,h,m,H,*_=r
        assert s==1 and g0==0 and all(x[1]==1 for a,b,x in z)
        assert h-sum(t*f-1 for a,b,(t,n,f,*_) in z)==2*(len(z)-1)
        if (k in (53,115,120,121,122,123,125,126,128,129,130)
                and (k==115 or len(z)==1)):
            continue
        if k not in (21,55,112):
            counts[k]=counts.get(k,0)+1
        t=lcm(*[x[0] for a,b,x in z])
        if t==1:continue
        twisted.add(k)
        if k==112:
            assert len(z)==1 and (p,q,h,m,t)==(5,4,5,15,3)
            assert z[0][:2]==((3,12),(15,))
            assert chain(4,15)==[-2]*3
            assert [j for j in (1,2) if
                    (Q(1,12)-Q(3,4)-Q(pow(j,-1,3),3)).denominator==1]==[1]
            assert reduce_to([-3,-1,-2,-2,-2],[2,2,2,2])==[1]
            continue
        assert len(z)==2 and (z[0][2][0],z[1][2][0])==(1,t)
        aa,bb,_=z[0]
        a,b,_=z[1]
        M=sum(aa)
        N=sum(a)//t
        assert M+t*N==m
        cap=Q(p*q*t,M)+Q(p*q,N)
        arms=[chain(q*t//j,p*t) for j in a if q*t>j]+[
              chain(p*t//j,q*t) for j in b if p*t>j]
        rem=Q(N,p*q*t)+sum(pair(v)[0] for v in arms)
        side=calc(p,q,aa,bb)
        allowed=[]
        for n in range(1,int(cap)+1):
            if n>=cap or gcd(n,t)!=1:continue
            h1=pow(n,-1,t)
            x2=rem-Q(h1,t)
            if x2.denominator!=1:continue
            allowed.append(n)
            h0=-(-t//n)
            x1=side[1]-h0
            # Negative continued fraction n/(n*h0-t).
            bridge=chain(n,-pow(t,-1,n))
            fan=[(0,1),(1,h0)]
            for u in bridge:
                fan.append(tuple(-u*b-a for a,b in zip(*fan[-2:])))
            assert fan[-1]==(n,t) and fan[-2][1]==h1
            assert all(y*X-x*Y==1 for (x,y),(X,Y) in zip(fan,fan[1:]))
            if k in (21,55):
                assert len(side[-1])==len(arms)==1
                graph=side[-1][0][::-1]+[x1]+bridge+[int(x2)]+arms[0]
                seq,want=targets[k,n]
                assert reduce_to(graph,seq)==want
                seen.add((k,n))
                print("chain",k,n,graph,seq,want)
        print("row",k,"M,N,t",M,N,t,"bound",cap,"corrected",rem,"n",allowed)
assert seen==targets.keys() and twisted=={4,12,21,39,55,112}
for a in (2,3,4):
    matrix=Matrix([[0,1,0],[1,0,1],[0,1,-a]])
    k=Matrix([-2,-2,a-2])
    assert (k.T*matrix.inv()*k)[0]==8-a
assert (len(counts),sum(counts.values()))==(13,41)
assert all(rows[k-1][0] in (3,4) and 6<=rows[k-1][3]<=12 for k in counts)
print("G179 conditional rows",counts)
