"""G170-171. Coarse row numbers are fixed by the tenth volume."""
from collections import Counter
from sympy import Matrix, diag, zeros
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

def blowdown(w,v,i):
    assert w[i]==-1 and len(w)==len(v)
    return tuple([x+int(abs(j-i)==1)*values[i] for j,x in enumerate(seq) if j!=i]
                 for seq,values in [(w,[1]*len(w)),(v,v)])

def line(w,v,indices):
    for i in indices:
        last=v[i]
        w,v=blowdown(w,v,i)
    return w,v,last

def intersection(b,arms):
    mat=diag(b,*[x for arm in arms for x in arm])
    idx=1
    for arm in arms:
        nx=0
        for _ in arm:
            mat[nx,idx]=mat[idx,nx]=1
            nx=idx
            idx+=1
    K=Matrix([-2-x for x in mat.diagonal()])
    return (K.T*mat.inv()*K)[0],mat.inv()[0,0]

lost={53,115,120,122,123,125,126,128,129,130}
old=Counter()
out=[]
counts=Counter()
for k,r in enumerate(sorted(prev.coarse(5)),1):
    for z,s,g0,K in details(5,r):
        old[k]+=1
        counts[(K,len(z))]+=1
        if K:
            assert (k,len(z)) in {(2,1),(2,2),(6,1),(31,1)}
            continue
        if k not in lost or len(z)!=1:
            out.append((k,z))
            continue
        assert z[0][2][0]==1
        p,q,h,m,H,*_=r
        d,b,f,l,c,arms=calc(p,q,*z[0][:2])
        KB,inv=intersection(b,arms)
        assert KB==c+f*f/d and inv==1/d
        assert h==f+(p+q+1)*d
        print(k,"B",b,"arms",arms,"length",l,"KB",KB,"b2 >",9-l-KB)
        if k in (115,120,123,129):
            assert h<=5 and KB<=10-m-l+1
            continue
        w=arms[0][::-1]+[b]+arms[1]
        v=[0]*len(w)
        v[len(arms[0])]=h
        if k in (53,125):
            if k==125:
                w,v,_=line(w,v,[2,2,1])
            assert w==[-2,0,-2] and 9-l-KB>=3
            continue
        if k==122:
            w,v,_=line(w,v,[3,2,1,0])
            assert w==[2] and 9-l-KB>=1
            continue
        if k==126:
            w,v,_=line(w,v,[1,1])
            assert w==[0,-2,-2,-2] and v==[4,2,0,0]
            # Blow up a general point of the zero component
            w,v=[-1,-1]+w[1:],[0]+v
        if k==128:
            w,v,_=line(w,v,[2,1])
            assert w==[-1,-1]+[-2]*4 and v==[2,4]+[0]*4
        if k==130:
            w,v,_=line(w,v,[1]*4)
            assert w==[-1,-1]+[-2]*6 and v==[8,2]+[0]*6
        w,v,last=line(w,v,[1]*(len(w)-1))
        a=w[0]
        assert v==[22] and a in [3,4,6]
        deg,rem=divmod(22-a+2,a)
        assert rem==0 and deg==last+1 and deg%2
        growth=22-a*last
        print("  section",a,"degree",deg,"poles",last,growth)
        assert (last,growth)=={126:(6,4),128:(4,6),130:(2,10)}[k]
new=Counter(k for k,z in out)
print("K,pieces",sorted(counts.items()))
print("conditional remainder by row",sorted(new.items()))
print("pieces",sorted(Counter(len(z) for k,z in out).items()))
assert (len(old),sum(old.values()),len(new),len(out))==(29,60,18,46)
assert all(old[k]-new[k]==1 for k in lost)
assert all(len(z)>1 for k,z in out if k==115 or k==53)
