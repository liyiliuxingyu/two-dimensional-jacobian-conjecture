"""Independent counter-clockwise check, changing the transition bearing internal rotation."""
from itertools import permutations
from functools import cache
from collections import Counter
from math import gcd
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
if not __debug__:
    raise RuntimeError
E=tuple(range(5))
S=list(permutations(E))
def prod(a,b):
    return tuple(a[i] for i in b)
def powr(a,n):
    if n<0:
        a=tuple(a.index(i) for i in E)
        n=-n
    if n==0:return E
    z=powr(a,n//2)
    return prod(prod(z,z),a) if n%2 else prod(z,z)
def conj(a,b):
    return prod(prod(a,b),powr(a,-1))
def trans(T):
    A={0}
    for _ in range(4):
        A.update({t[i] for i in A for t in T})
    return len(A)==5
@cache
def tables(P,L,tree):
    # Here T_i = L^{-1} T_{i+j} L, T_{i+k} = P^{-1} T_i P.
    # Thus T_{i+1} = C T_i C^{-1} for C=L^a P^{-b}, aj+bk=1.
    if prod(P,L)!=prod(L,P):return ()
    if not tree:
        return ((P,),) if sum(i!=x for i,x in enumerate(P))==2 else ()
    k,j=tree[0]
    a=pow(j,-1,k);b=(1-a*j)//k
    C=prod(powr(L,a),powr(P,-b))
    U=prod(powr(L,k),powr(P,j))
    h=powr(U,a)
    out=[]
    for V in S:
        # (D C)^k = P C^k = U^a
        if powr(V,k)!=h:continue
        D=prod(V,powr(C,-1))
        for T in tables(D,U,tree[1:]):
            blocks=[None]*k
            # Internal transfer on the very first crossing, with target j mod k.
            for i in range(1,k+1):
                pos=i*j%k
                M=prod(powr(L,i-k),powr(P,i*j//k-j))
                blocks[pos]=tuple(conj(M,t) for t in T)
            out.append(sum(blocks,()))
    return tuple(out)
def order(tree):
    z=1
    for a,b in tree:z*=a
    return z
def word(tree,index,first=0):
    if not tree:return [],first
    k,j=tree[0]
    n=order(tree)
    w=n//k
    i,r=divmod(index,w)
    t,l=divmod(i+j,k)
    M=range(1+first,1+first+n)
    path=[-a for a in reversed(M)]*t if t>0 else list(M)*(-t)
    sub=first+l*w
    if i!=0:return path,sub+r
    more,dest=word(tree[1:],r,sub)
    return path+more,dest
def groups(T,tree,delta):
    # Lift only moved edges. Contract a tree with the opposite preferred orientation.
    edges={};forest=list(E)
    for k in reversed(range(len(T))):
        i,j=[i for i in E if i!=T[k][i]]
        if forest[i]!=forest[j]:
            forest=[f if f!=forest[i] else forest[j] for f in forest]
        else:edges[k,j]=len(edges)
        edges[k,i]=len(edges)
    n=len(edges)
    assert n==2*len(T)-4
    def lift(i,W):
        v=[0]*n
        for a in W:
            k=abs(a)-1
            j=T[k][i]
            p=i if a>0 else j
            if (k,p) in edges:v[edges[k,p]]+=1 if a>0 else -1
            i=j
        return i,v
    rel=[]
    for k in range(len(T)):
        arc,h=word(tree,k)
        # inverse sides subtracted rather than reading a concatenated relator.
        for i in E:
            j,x=lift(i,[k+1]+arc)
            l,y=lift(i,arc+[h+1])
            assert j==l
            if x!=y:rel.append([a-b for a,b in zip(x,y)])
    W=[];root=len(T)-1
    k=root
    for _ in T:
        A,k=word(tree,k)
        W+=A
    assert k==root
    s=sum(1 if a>0 else -1 for a in W)
    exponent=2*delta-s
    W+=[root+1]*(exponent) if exponent>=0 else [-(root+1)]*(-exponent)
    p=max(i for i in E if T[root][i]!=i)
    q,a=lift(p,W)
    assert q==p
    q,b=lift(p,[root+1,root+1])
    assert q==p
    def sf(v):
        return tuple(abs(int(u)) for u in smith_normal_form(Matrix(v),domain=ZZ).diagonal() if abs(int(u))!=1)
    return tuple(sf(v) for v in [rel,rel+[b],rel+[a]])
def check(n,m,ps,delta):
    current=n
    pp=0;tree=[]
    for p in (m,)+ps:
        rest=gcd(p,current)
        tree.append((current//rest,(pp-p)//rest)) # CCW motion
        current=rest
        pp=p
    tree=tuple(tree)
    T={t for p in S for t in tables(p,E,tree) if trans(t)}
    cnt=Counter()
    while T:
        t=min(T)
        O={tuple(conj(v,p) for p in t) for v in S}
        assert O<=T and len(O)==120
        T-=O
        cnt[groups(t,tree,delta)]+=1
    print(n,m,ps,delta,tree,cnt)
    return cnt

# G64 rows, explicit to keep the independent check self-contained.
rows=[
    (1, 6, 9, (), 3, 2, 2, 6, 4),
    (1, 6, 9, (), 3, 4, 0, 12, 6),
    (1, 8, 12, (), 4, 3, 2, 12, 7),
    (1, 8, 12, ((2, 2),), 2, 5, 2, 10, 6),
    (2, 6, 8, (), 2, 9, 2, 18, 10),
    (2, 6, 8, (), 2, 11, 0, 22, 11),
    (2, 6, 9, (), 3, 4, 0, 12, 6),
    (2, 6, 9, (), 3, 5, -1, 15, 7),
    (2, 6, 10, (), 2, 13, 2, 26, 14),
    (2, 6, 15, (), 3, 8, 2, 24, 13),
    (2, 8, 12, (), 4, 3, 2, 12, 7),
    (2, 8, 12, (), 4, 5, 0, 20, 10),
    (2, 8, 12, ((2, 6),), 2, 9, 2, 18, 10),
    (2, 8, 12, ((2, 6),), 2, 11, 0, 22, 11),
    (2, 8, 12, ((2, 10),), 2, 13, 2, 26, 14),
    (2, 10, 15, (), 5, 4, 2, 20, 11),
    (2, 12, 18, ((2, 4),), 2, 13, 2, 26, 14),
    (2, 12, 18, ((3, 3),), 3, 8, 2, 24, 13),
]
def verify():
    stats=Counter()
    valid=0
    for excess,n,m,middle,d,u,h,b,delta in rows:
        # u_i - c_{i-1} u_{i-1} is p_i - p_{i-1}.
        prev=m
        a,e=n,gcd(n,m)
        p=m
        ps=[]
        for new,r in middle+((1,u),):
            p+=r-(a//e)*prev
            assert gcd(e,p)==new
            ps.append(p)
            a,e=e,new
            prev=r
        assert a==d and 1-n-p==h and d*u==b and h+b==2*delta
        if not all(v>w for v,w in zip([m]+ps,ps)):
            print("invalid",n,m,ps)
            continue
        valid+=1
        cnt=check(n,m,tuple(ps),delta)
        for (_,y,x),count in cnt.items():
            stats[(excess,y,x)]+=count
    assert valid==15
    assert stats=={(1,(),(5,)):3,(2,(),(5,)):3,(2,(),(4,)):1,(2,(3,),(3,)):9,(2,(3,),(15,)):1}
    print("checked",valid,"rows and",sum(stats.values()),"transitive orbits")
if __name__=="__main__":
    verify()
