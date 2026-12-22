"""Weighted elimination for G561--562. All proposed exclusions use full column
rank after reduction, never a count of finite-field solutions.
"""
import argparse
from flint import nmod_mat
from collections import defaultdict
from functools import lru_cache
from math import isqrt
import sympy as S


def split(N):
    for prime in S.primerange(32003, 65000):
        ls = S.sqrt_mod(12*N, prime, all_roots=True)
        if len(ls) == 2:
            roots = [int((3+s)*pow(3-4*N, -1, prime) % prime) for s in ls]
            if all(((3-4*N)*L*L-6*L+3)%prime == 0 and
                   all((2*(3-4*N+i)*L-6)%prime for i in range(2*N-1)) and
                   ((4*N-3)*L+3)%prime for L in roots):
                return prime, roots


def obstruction(N,L,p):
    # Coefficients stored by loss of degree at infinity.
    z=(0,)*(N-1)
    def atom(i):
        return {tuple(int(k == i) for k in range(N-1)):1}
    def c(n):
        return {z:n%p} if n%p else {}
    def linear(*pairs):
        out=defaultdict(int)
        for a,b in pairs:
            for m,x in b.items():
                out[m]+=x*a
        return {k:v%p for k,v in out.items() if v%p}
    def mul(a,b):
        out=defaultdict(int)
        for m,x in a.items():
            for n,y in b.items():
                out[tuple(i+j for i,j in zip(m,n))]+=x*y
        return {k:v%p for k,v in out.items() if v%p}
    def conv(a,b,i):
        return linear(*[(1,mul(a[j],b[i-j])) for j in range(len(a)) if 0<=i-j<len(b)])
    def times(a,b):
        return [conv(a,b,i) for i in range(len(a)+len(b)-1)]
    def get(a,i):
        return a[i] if 0<=i<len(a) else {}
    beta=atom(N-2)
    B=[c(1)]+[atom(i) for i in range(N-2)]+[{},linear((-pow(2,-1,p),beta))]
    B2=times(B,B)
    B3=times(B,B2)
    B4=times(B2,B2)
    E=[linear((6,b),(3,mul(beta,get(B,i-N)))) for i,b in enumerate(B2)]
    H=[linear((3,b),(3,mul(beta,get(B3,i-N)))) for i,b in enumerate(B4)]
    D=[c(L)]
    def form(i):
        return linear((3-4*N+i,conv(D,D,i)),(-1,conv(E,D,i)),(1,H[i]))
    assert not form(0)
    for i in range(1,2*N-1):
        D.append(linear((-pow(2*(3-4*N+i)*L-6,-1,p),form(i))))
        assert not form(i)
    gamma=linear((-pow((4*N-3)*L+3,-1,p),form(2*N-1)))
    D += [linear((-1,gamma)),linear((-pow(4,-1,p),mul(beta,beta)))]
    def base(i):
        ii=i-(2*N-1)
        return linear((1,form(i)),(1,mul(gamma,get(D,ii))),(-3,mul(gamma,get(B2,ii))))
    assert not base(2*N-1)
    # base = 3*delta*(beta*w^2 B + gamma*w^3)
    rows=[]
    for i in range(2*N,4*N+1):
        a=base(i)
        b=linear((3,mul(beta,get(B,i-(3*N-2)))),(3,gamma if i==4*N-3 else {}))
        if a or b:
            rows.append((i,a,b))
    eq=[]
    for i,a,b in rows:
        if i < 3*N-2 and a:
            assert not b
            eq.append((i,a))
        if b:
            for j,e,f in rows:
                if j>=i or not f: continue
                q=linear((1,mul(a,f)),(-1,mul(b,e)))
                if q:
                    eq.append((i+j-(2*N-2),q))
    weights=tuple(range(1,N-1))+(N,)
    def wt(m): return sum(i*j for i,j in zip(weights,m))
    assert all(wt(m)==i for i,a in eq for m in a)
    assert all(wt(m)==2*N-1 for m in gamma)
    for i,a,b in rows:
        assert all(wt(m)==i for m in a)
        assert all(wt(m)==i-(2*N-2) for m in b)
    return weights,eq,gamma,rows

@lru_cache(None)
def mons(weights,n):
    if n<0: return ()
    if not weights: return ((),) if not n else ()
    w=weights[-1]
    return tuple(m+(i,) for i in range(n//w+1) for m in mons(weights[:-1],n-i*w))



def flint_rank(w,e,p,n):
    cols={m:i for i,m in enumerate(mons(w,n))}
    q=sum(len(mons(w,n-i)) for i,a in e)
    A=nmod_mat(q,len(cols),p)
    r=0
    for i,a in sorted(e,key=lambda z:len(z[1])):
        for m in mons(w,n-i):
            for t,u in a.items():
                A[r,cols[tuple(k+l for k,l in zip(m,t))]]=u
            r+=1
    assert q==r
    return len(cols),r,A.rank()

def witness(w,N,n):
    for m in mons(w,2*N-1):
        subset=tuple(i for i,j in zip(w,m) if j)
        if not mons(subset,n):return False
    return True


def check(N,n):
    p,roots=split(N)
    assert p>4*N and S.isprime(p) and len(set(roots))==2
    # In the nonsplit-over-Q case it suffices to exhibit one specialization.
    if isqrt(12*N)**2 != 12*N:
        roots=roots[:1]
    for L in roots:
        w,e,g,rows=obstruction(N,L,p)
        assert witness(w,N,n)
        c,r,t=flint_rank(w,e,p,n)
        print(f"N={N} q={2*N-1} p0={p} lambda={L} wt={n} rows={r} cols={c} rank={t}",flush=True)
        assert t==c


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--large",action="store_true")
    args=parser.parse_args()
    if args.large:
        check(7,47)
    else:
        for N,n in [(3,14),(4,19),(5,27),(6,36)]:
            check(N,n)
