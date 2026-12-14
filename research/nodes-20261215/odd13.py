"""Odd profile of G150, retaining eta and d1, characteristic zero via weighted reduction."""
from pathlib import Path
from math import isqrt
from functools import lru_cache
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")


def equations(n,p,lam,weights=None):
    assert n%2 and p>4*n and sp.isprime(p)
    assert (16*(4*n-3)*lam**2 + 24*lam - 3) % p == 0
    assert (32*(4*n-3)*lam + 24) % p != 0
    # Exponents occupy 7 bits. All weights are positive and total weight <128.
    assert 4*n<128
    all_weights=tuple(range((n-3)//2,0,-1))
    w=all_weights if weights is None else weights
    assert w==tuple(i for i in all_weights if i in w)
    E=[{} for _ in range(n+1)]
    E[0]={1:1}
    for j in range(len(w)):
        E[n-2*w[j]]={128**(j+1):1}
    E[n]={0:1}
    D=[{} for _ in range(2*n+1)]
    D[0]={2:-pow(4,-1,p)%p}
    D[2*n]={0:lam}

    def reduce(P):
        return {m:a%p for m,a in P.items() if a%p}

    def add(P,s,A,B,offset=0):
        for i,x in A.items():
            k=i+offset
            y=x*s
            for j,z in B.items():
                P[j+k]=P.get(j+k,0)+y*z

    def product(a,b):
        out=[{} for _ in range(len(a)+len(b)-1)]
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                add(out[i+j],1,x,y)
        return [reduce(P) for P in out]

    E2=product(E,E)
    E3=product(E2,E)
    E4=product(E2,E2)

    def at(a,i):
        return a[i] if 0<=i<len(a) else {}

    def residual(t):
        out={m:-3*v for m,v in E4[t].items()}
        add(out,6,E[0],at(E3,t))
        add(out,-12,D[1],at(E2,t-1))
        add(out,-8,D[2],at(E,t-2),1)
        if t==3:
            add(out,-16,D[1],D[2])
        for i in range(max(0,t-2*n),min(t,2*n)+1):
            j=t-i
            add(out,16*(2*j-3),D[i],D[j])
            add(out,24,D[i],E2[j])
            add(out,-24,D[i],at(E,j),1)
        add(out,16,D[1],at(D,t-1))
        return reduce(out)

    assert not residual(4*n)
    for i in range(2*n-1,0,-1):
        t=2*n+i
        y=(16*(4*n+2*i-6)*lam+24 if i>1 else 16*(4*n-3)*lam+12)%p
        a=residual(t)
        D[i]={0:1}
        assert y and residual(t)==(a|{0:y}) and 0 not in a
        D[i]={m:-v*pow(y,-1,p)%p for m,v in a.items()}
        assert not residual(t)
    assert all(not residual(i) for i in range(4))
    P=residual(2*n)
    b=P.pop(2)
    assert b and all(m%128==0 for m in P)
    T={m:-v*pow(b,-1,p)%p for m,v in P.items()}
    if weights is None:
        print("n",n,"p",p,"lambda",lam,"eta**2 pivot",b,flush=True)
    else:
        assert (n,p,lam,b) in ((27,127,19,7),(27,127,59,123))
    out=[]
    for t in range(2*n-1,3,-1):
        P=residual(t)
        assert all(m%128 in (t%2,2+t%2) for m in P)
        lo,hi=({m-m%128:v for m,v in P.items() if m%128//2==j} for j in range(2))
        add(lo,1,hi,T)
        wt=(4*n-t-(t%2)*n)//2
        f={tuple((m>>(7*(i+1))) % 128 for i in range(len(w))):v for m,v in reduce(lo).items()}
        assert len(f)==len(reduce(lo))
        assert all(sum(i*j for i,j in zip(m,w))==wt for m in f)
        out.append((wt,f))
    return w,out


@lru_cache(None)
def monomials(w,d):
    if d<0:
        return []
    if not w:
        return [()] if d==0 else []
    return [(i,)+x for i in range(d//w[0]+1) for x in monomials(w[1:],d-i*w[0])]


def check(w,eq,d,p):
    cols={m:i for i,m in enumerate(monomials(w,d))}
    nr=sum(len(monomials(w,d-t)) for t,f in eq if f)
    nc=len(cols)
    from flint import nmod_mat
    A=nmod_mat(nr,nc,p)
    i=0
    for t,f in eq:
        if not f:
            continue
        for m in monomials(w,d-t):
            for u,a in f.items():
                A[i,cols[tuple(x+y for x,y in zip(m,u))]]=a
            i+=1
    assert i==nr
    rank=A.rank()
    print("weights",w,"degree",d,"matrix",nr,nc,"rank",rank,flush=True)
    return nc==rank and nc>0


def labels(m):
    assert max(m[:-1])<32
    return sum(x << (5*j) for j,x in enumerate(m[:-1]))


def identity(w,eq):
    p=107
    vec=bytes.fromhex(Path(__file__).with_name("odd23.rows").read_text(encoding="ascii"))
    assert len(monomials(w,46))==38047
    assert len(vec)==46122 and max(vec)<p
    out={}
    i=used=terms=0
    # Ignore the last variable of weight 1: its power follows by homogeneity.
    data=[(t,[(labels(m),a) for m,a in f.items()]) for t,f in eq]
    for d in range(47):
        for t,f in data:
            for mult in sorted(labels(m+(0,)) for m in monomials(w[:-1],d-t)):
                coef=vec[i]
                i+=1
                if not coef:
                    continue
                used+=1
                terms+=len(f)
                for j,a in f:
                    out[mult+j]=out.get(mult+j,0)+coef*a
    assert i==len(vec)
    assert {m:a%p for m,a in out.items() if a%p}=={0:1}
    print("n=23 weight 46, rows",i,"used",used,"products",terms,"result e21^46",flush=True)


def prove(n,p,lam,ds):
    assert isqrt(3*n)**2 != 3*n
    w,eq=equations(n,p,lam)
    for d in ds:
        if d==1:
            assert (n,p,lam)==(23,107,92) and w==tuple(range(10,0,-1))
            identity(w,eq)
        else:
            assert check(w,eq,d,p)
        keep=[j for j,u in enumerate(w) if d%u]
        drop=[j for j,u in enumerate(w) if not d%u]
        eq=[(t,{tuple(m[j] for j in keep):a for m,a in f.items() if not any(m[j] for j in drop)}) for t,f in eq]
        w=tuple(w[j] for j in keep)
    assert not w


if __name__=="__main__":
    prove(15,101,40,[23,24,25])
    prove(19,107,30,[34,35,36,40])
    prove(23,107,92,[1,46,48,45,70])
