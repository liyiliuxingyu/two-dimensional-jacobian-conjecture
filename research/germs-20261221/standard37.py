"""Length by local leading terms and S-polynomials, modulo (a,b,c)^(K+1).
The truncated Buchberger reductions terminate as the total degree is bounded.
A gap in the graded quotient detects the full length by Nakayama's lemma.
"""
from flint import fmpq as Q
from collections import deque
from sympy import symbols, Poly, QQ, Rational, expand

a,b,c=symbols("a b c")


def quartic(l):
    # [v^(-i-1)](v^4+a v^2+b v+c)^(l/4), i=0,1,2
    data=[1,0]
    for d in range(2,l+4):
        data.append(expand(sum(Rational((4+l)*j-4*d,4*d)*x*data[d-j]
                               for j,x in enumerate((a,b,c),2) if j<=d)))
    return data[-3:]


def sparse(f):
    return {(sum(e),)+e: Q(int(x.p),int(x.q)) for e,x in Poly(f,a,b,c,domain=QQ).terms()}


def plus(u,v):
    return tuple(i+j for i,j in zip(u,v))


def weighted(f,mm,k):
    return {plus(e,mm):v for e,v in f.items() if e[0]+mm[0]<=k}


def ratio(a,b):
    if any(x<y for x,y in zip(a,b)):
        return None
    return tuple(x-y for x,y in zip(a,b))


def reduce_poly(f,hs,k):
    while f:
        u=min(f)
        for l,h in hs:
            r=ratio(u,l)
            if r is not None:
                for v,x in weighted(h,r,k).items():
                    if v==u:
                        continue
                    f[v]=f.get(v,0)-f[u]*x
                    if not f[v]:
                        del f[v]
                del f[u]
                break
        else:
            y=f[u]
            return (u,{e:x/y for e,x in f.items()})
    return None


def local_length(fs,k):
    todo=deque()
    hs=[]
    for f in fs:
        todo.append({e:x for e,x in f.items() if e[0]<=k})
    while todo:
        reduced=reduce_poly(todo.popleft(),hs,k)
        if reduced is None:
            continue
        l,h=reduced
        for m,g in hs:
            v=tuple(max(x,y) for x,y in zip(l[1:],m[1:]))
            w=(sum(v),)+v
            if w[0]>k:
                continue
            row=weighted(h,ratio(w,l),k)
            for e,y in weighted(g,ratio(w,m),k).items():
                row[e]=row.get(e,0)-y
                if not row[e]:
                    del row[e]
            if row:
                todo.append(row)
        hs.append((l,h))
    profile=[]
    for r in range(k+1):
        count=0
        for i in range(r+1):
            for j in range(r-i+1):
                e=(r,i,j,r-i-j)
                if not any(ratio(e,l) is not None for l,h in hs):
                    count+=1
        profile.append(count)
        if count==0:
            return sum(profile),r
    return None


def check(d,f,extra=()):
    m=4*d-2
    exps=[m,f,*extra]
    fs=[sparse(sum((i+1)*F for i,F in enumerate(col))) for col in zip(*(quartic(l) for l in exps))]
    one=(4*d+1)*d*(d-1)//6
    two=(f+3)*d*d//2
    assert m<f and f%2==1
    k=12
    while k<=512:
        result=local_length(fs,k)
        if result is not None:
            length,z=result
            assert length==one+two
            print("exponents",exps,"first zero",z,"one two length",one,two,length,flush=True)
            return
        k*=2
    raise AssertionError(exps)


for d,f in [(1,3),(1,5),(2,7),(2,9),(2,11)]:
    check(d,f)
