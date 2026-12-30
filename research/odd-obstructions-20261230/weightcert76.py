"""Weighted homogeneous elimination at split primes. No sampling of coefficient values."""
from functools import lru_cache
from math import isqrt
from flint import nmod_mpoly_ctx,nmod_mat

def roots(q):
    N=2*q+1
    for p in range(1009,4000,2):
        if p<=2*N+1 or any(p%i==0 for i in range(2,isqrt(p)+1)):
            continue
        R=[h for h in range(p) if ((1-2*N)*h*h+6*h+3)%p==0]
        if len(R)==2 and all(((1-N-i)*h+3)%p for h in R for i in range(1,N)):
            assert all(((1-2*N)*h+3)%p for h in R)
            return p,R
    raise ArithmeticError("no split prime in range")

def forms(q,p,h):
    N=2*q+1
    ring=nmod_mpoly_ctx.get(tuple('u'+str(i) for i in range(1,q)),p)
    assert ring.is_prime()
    Z=[ring.constant(0)]*(N+1)
    B=(ring.constant(1),)+ring.gens()
    for i,a in enumerate(B):
        for j,b in enumerate(B):
            Z[N-i-j]+=a*b
    assert Z[0]==0 and Z[1]==0 and Z[N]==1
    H=[ring.constant(0)]*(N+1)
    H[N]=ring.constant(h)
    def quad(k):
        return sum(((1-k)*H[i]+6*Z[i])*H[k-i]+3*Z[i]*Z[k-i]
                   for i in range(max(1,k-N),min(N+1,k)))
    def lin(k):
        return (1-2*k)*H[k]+3*Z[k]
    assert quad(2*N)==0
    for i in range(N-1,0,-1):
        H[i]=-pow(2*((1-N-i)*h+3),-1,p)*quad(N+i)
        assert quad(N+i)==0
    AN=quad(N)
    BN=lin(N)
    assert BN
    out={}
    for j in range(N-1,1,-1):
        F=BN*quad(j)-AN*lin(j)
        out[2*N-j]={tuple(map(int,a)):int(b) for a,b in F.terms()}
        assert all(sum(i*x for i,x in enumerate(a,1))==2*N-j for a in out[2*N-j])
    return out

@lru_cache(None)
def mon(w,d):
    if not w:
        return ((),) if d==0 else ()
    return tuple((t,)+v for t in range(d//w[0]+1) for v in mon(w[1:],d-w[0]*t))

def specialize(F,w):
    return {k:{tuple(m[i-1] for i in w):a for m,a in f.items()
               if all(i in w or e==0 for i,e in enumerate(m,1))}
            for k,f in F.items()}

def matrix(p,F,w,d,limit=6000):
    cols=mon(w,d)
    rows=sum(len(mon(w,d-k)) for k,f in F.items() if f)
    if not cols or rows<len(cols):
        return 0,rows,len(cols)
    if len(cols)>limit:raise ArithmeticError((d,rows,len(cols)))
    position={m:i for i,m in enumerate(cols)}
    A=nmod_mat(rows,len(cols),p)
    row=0
    for k,f in F.items():
        if f:
            for shift in mon(w,d-k):
                for m,a in f.items():
                    v=tuple(x+y for x,y in zip(m,shift))
                    A[row,position[v]]=a
                row+=1
    assert row==rows
    return A.rank(),rows,len(cols)

def solve(q,p,h):
    F=forms(q,p,h)
    w=tuple(range(1,q))
    result=[]
    while w:
        f=specialize(F,w)
        for d in ([44] if q==7 and len(w)==6 else range(w[0],300,w[0])):
            rank,n,m=matrix(p,f,w,d)
            if rank==m:
                result.append((w,d,n,m))
                w=tuple(i for i in w if d%i)
                break
        else:raise AssertionError(w)
    return result

for q in range(2,8):
    p,R=roots(q)
    out=[solve(q,p,h) for h in R]
    assert out[0]==out[1]
    print("q",q,"prime",p,"roots",*R)
    for w,d,n,m in out[0]:
        print("weights",w,"degree",d,"rows",n,"columns = rank",m)
