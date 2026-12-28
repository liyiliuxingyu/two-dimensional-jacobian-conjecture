"""The internal nodes for the two degree-96 tables. No import of the
terminal/splitting filters used to generate the tables. Compare G256, G1430.
"""
from ast import literal_eval
from fractions import Fraction as F
from itertools import product
from functools import cache
from math import gcd,ceil
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

def parts(n,lo=1):
    if n==0:
        yield ()
    for a in range(lo,n+1):
        for rest in parts(n-a,a):
            yield (a,)+rest

@cache
def below(p,q,m,J,x,r,g,cap):
    ans=set()
    S=p+q
    h=F(J,S*m-1)
    v,s=h.numerator,h.denominator
    if J>m and (p%s==0 or q%s==0) and ((S*m-1)%s==0 and gcd(s,S*v)==1) and S*h<x:
        ans.add((0,(),((m,J,r,s,v),)))
    for l in range(2,S*m):
        if l*g%m or l%m==0 or cap is not None and F(l,m)>cap:
            continue
        T=F(J,l-1)
        D=F(l,m)*T
        f=D.denominator
        if D>=x or f>m or (l-1)%f or f%T.denominator or (l*J)%m:
            continue
        for z in range(m%f,m,f):
            for roots in parts((m-z)//f):
                if not 2<=f*len(roots)+(z>0)<=l:
                    continue
                t=gcd(g,z,*roots)
                if l*t%m==0 or any(l*u==m for u in (z,)+roots):
                    continue
                if cap is not None and F(l,m)<cap and any((cap*u).denominator>1 for u in (z,)+roots):
                    continue
                seq=[]
                for a,b in [(z,1)]+[(u,f)for u in roots]:
                    if l*a>m:
                        j=b*(D*a-T)
                        assert j.denominator==1 and 0<j<J
                        seq.append(below(p,q,a,int(j),b*D,r*b,t,cap))
                assert seq
                for choice in product(*seq):
                    assert all(i[0]==0 for i in choice)
                    out=tuple(sorted(a for i in choice for a in i[2]))
                    pattern=tuple(sorted(roots*f+((z,) if z else ())))
                    ans.add((l,pattern,out))
    return tuple(sorted(ans))

def check(B,a0,p,q,edges,cap,active):
    d=g=B
    a=a0
    data=[]
    for l,r,k,h,roots in edges:
        W=r*d-k*a
        assert (r-k)*d==W*l and d-h==sum(roots)*k and g*l%d==0
        g=gcd(g,*roots)
        assert g*l%d
        for u in roots:
            J=u*(r-k)-W
            assert J!=0
            if J>0:
                data.append(below(p,q,u,J,r-k,r,g,cap))
        a-=r*sum(roots)
        d=h
    assert 0<=a<d
    assert data
    for choices in product(*data):
        active.add((p,q,B,a0,choices))


def code(p,q,B,a,ch):
    l=root=0
    if len(ch)==1:
        l,root,_=ch[0]
    terms=tuple(sorted(r for xx in ch for r in xx[2]))
    key=B,a,p,q
    if B==6:
        assert key==(6,15,15,4)
        return "G282b"
    if key==(8,28,11,2):
        assert terms==((6,14,4,11,2),)
        return "G1537"
    if key==(12,33,3,2):
        assert terms==((8,13,3,3,1),)
        return "G1555"
    if key==(12,33,7,2):
        assert terms==((4,5,3,7,1),)*2
        return "G1623"
    if key==(12,36,3,2):
        if l==21:
            assert root==(1,1,1,1,5) and terms==((1,4,16,1,1),(5,8,4,3,1))
            return "G1642"
        assert terms in (((8,13,3,3,1),),((8,13,4,3,1),))
        assert l==0 or l==6 and root==(1,8)
        return "G1639+G1555"
    if key==(12,36,7,2) and len(terms)==2:
        assert terms in (((4,5,3,7,1),)*2,((4,5,4,7,1),)*2)
        assert l==0 or l==6 and root==(1,4,4)
        return "G1646"
    if key==(16,48,3,2):
        assert l==6 and root==(1,11) and terms==((11,18,4,3,1),)
        return "G1641"
    if key==(25,55,3,2):
        assert terms==((11,18,5,3,1),)
        return "two phases"
    assert len(terms)==1
    t,J,r,s,v=terms[0]
    assert s==p and v==1 and q*t%p==1
    if B==8:
        assert (p,(t,J,r),l) in ((4,(3,5,8),3),(7,(5,7,4),0),(11,(4,5,4),3))
    else:
        assert B==12
        if p==7:
            assert a==36 and t==4 and r in (3,4,8)
        elif p==13:
            assert a in (30,36) and t==7 and r==3
        elif p==11:
            assert a==30 and t==6 and r==3 and l==5
        else:
            assert p==17 and a==28 and t==9 and r==3
    k=(q*t-1)//p
    delta=q*B-q*t-k-1+(12 if p==7 and q==3 else 0)
    assert k==1 and delta>-2 or k==2 and delta>2*p-2
    return "degree %s, lower %s"%(k,delta)

data=Path(__file__).with_name("extend.log").read_text(encoding="utf8")
n=7
seen=[]
for line in data.splitlines():
    if line.startswith("standard"):
        n=6
    if not line.startswith("96 "):
        continue
    row=line.split(" ",n)
    edges=literal_eval(row[-1])
    if n==7:
        _,A,B,p,q,b,a0=map(int,row[:-1])
        m,cap=q*B,None
    else:
        _,A,B,b,m,a0=map(int,row[:-1])
        p,q,cap=3,2,F(m,B)-1
    assert m*(A+B)==96*B and a0<=A and (A-a0<B+9 or m<18)
    if m<18:
        assert m==16
        print("already under the partial bound",A,B,m)
    else:
        cur=set()
        check(B,a0,p,q,edges,cap,cur)
        if not cur:
            assert p==9 and q==2 and a0==36 and B==12 or (A,B,m)==(60,20,24)
            print(A,B,p,q,b,a0,"no feasible tree")
        for u in sorted(cur):
            print(A,B,p,q,b,a0,u[-1],code(*u))
    seen.append(n)
assert seen==[7]*24+[6]*4
for d in range(5,12):
    k=ceil(F(d,4))
    capsum=2*ceil(F(7*k-2,5))+ceil(F(k,3))
    assert 1<=k<=6 and 4*k<4+d and d+1-k<=capsum
    print("degree",d,"outside",k,"inside",d+1-k,"capacity",capsum)
print("Checked all 28 rows with total 96.")
