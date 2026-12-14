"""G170-176. Coarse row numbers are fixed by the tenth volume."""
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

lost={53,115,120,121,122,123,125,126,128,129,130}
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
        if k==115 and len(z)==2:
            p,q,h,m,H,*_=r
            assert (p,q,h,m,H)==(6,5,3,7,4)
            assert [(u,v,w[:3]) for u,v,w in z]==[
                ((1,),(1,),(1,1,1)),((1,5),(6,),(1,1,2))]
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
        if k==121:
            assert (p,q,h,m,b,KB)==(8,7,2,7,-2,0)
            assert arms==[[-2]*n for n in (7,3,1)]
            # m_i multiplicities in K+H, contact from outside the four lines.
            choices=[]
            for m2 in [1,2]:
                for m3 in range(1,m2+2):
                    contact=[2-m2,2*m2-1-m3,2*m3-m2]
                    if min(contact)>=0 and any(y>=x+1 for x,y in zip([1,m2,m3],contact)):
                        choices.append((m2,m3,contact))
            assert choices==[(2,3,[0,0,4])]
            continue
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
assert (len(old),sum(old.values()),len(new),len(out))==(29,60,16,44)
assert all(old[k]-new[k]==1+(k==115) for k in lost)
assert not new[115] and new[53]==1
assert {k for k,z in out if len(z)==1}=={9,13,16,23,29,34,37,112}
rows=sorted(prev.coarse(5))
for k in new:
    p,q,h,m,H,*_=rows[k-1]
    assert p==q+1 and 2<=q<=4 and 4<=h<=9 and 6<=m<=15 and 2<=H<=3
    assert (p==5)==(m==15)==(k==112)
    assert (h==4)==(k==29)
print("G176: slope, intersection and genus formulas")
from sympy import symbols, cancel
q,n,b=symbols("q n b")
ks=7-q-n-b
u=2*(q+1)
kB=3-u*(q+2)/(q*(q+1))
lk=ks+u*kB+2*(q-2)**2/q
ls=ks+2*u*kB+u**2*(q+2)/(q*(q+1))+2*(q-2)**2/q
assert cancel(lk-ks-4*q+14)==0 and cancel(ls-ks-10*q+8)==0
assert cancel(1+(ls+lk-(2*n-2))/2-(6*q-2-b-2*n))==0
assert ((q+1)**2-(n+1)-q*(q-1)-(3*q-n)).expand()==0
print("G175-176 conditional counts and identities passed")
