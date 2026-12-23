"""Homogeneous elimination for the odd part of the quadratic / quintic chart."""
import sympy as s
from functools import lru_cache
from collections import defaultdict
from flint import nmod_mat


def cubic(n,r):
    return 15*r**3-45*r**2+15*(3-4*n)*r-(5-8*n)*(3-4*n)


def matrix(n,r,j,p):
    c=(15-5*r)*pow(3-4*n,-1,p)%p
    return s.Matrix([[3-4*n+2*j,0,5],[3*r,5-8*n+2*j,3*c],[0,r,pow(r,-1,p)]])


def prime(n,small=False):
    x=s.Symbol('x')
    assert s.Poly(cubic(n,x),x).is_irreducible
    interval=(103,253) if small else (32003,65000)
    for p in s.primerange(*interval):
        if p<=8*n:continue
        for r in range(1,p):
            if cubic(n,r)%p==0 and all(matrix(n,r,j,p).det()%p for j in range(1,2*n-1)):
                return int(p),r
    raise ValueError(n)


def make(n,r,p,want=False):
    assert n>=2 and p>8*n and s.isprime(p) and cubic(n,r)%p==0
    z=(0,)*n
    def atom(i):
        return {tuple(int(k == i) for k in range(n)):1}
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
    t=atom(n-2)
    sig=atom(n-1)
    def plus(*lists):
        return [linear(*[(k,get(v,i)) for k,v in lists]) for i in range(max(len(v) for _,v in lists))]
    def shift(a,i):
        return [{}]*i+[a]
    B=[c(1)]+[atom(i) for i in range(n-2)]+[{},linear((-pow(2,-1,p),t))]
    T=shift(t,n)
    B2=times(B,B); B3=times(B,B2); B4=times(B,B3)
    T2=times(T,T)
    S=shift(sig,2*n-1)
    left=plus((15,B2),(10,times(T,B)),(1,S),(1,T2))
    F2=plus((15,B4),(20,times(T,B3)),(6,times(B2,S)),(6,times(T2,B2)),(3,times(times(T,B),S)))
    F3=plus((1,times(B3,B3)),(2,times(T,times(B2,B3))),(1,times(T2,B4)),(1,times(S,B4)),(1,times(T,times(S,B3))))
    # Gamma enters only after these high-degree terms.
    C=[c((15-5*r)*pow(3-4*n,-1,p))]; E=[c(pow(r,-1,p))]; R=[c(r)]
    def row(i):
        return [linear((3-4*n+2*i,get(C,i)),(5,get(R,i)),(-1,get(left,i))),
                linear((5-8*n+2*i,get(E,i)),(3,conv(C,R,i)),(-1,get(F2,i))),
                linear((1,conv(E,R,i)),(-1,get(F3,i)))]
    assert not any(row(0))
    for i in range(1,2*n-1):
        M=matrix(n,r,i,p)
        inv=M.adjugate()*pow(int(M.det()),-1,p)
        a=row(i)
        for col,ls in enumerate((C,E,R)):
            ls.append(linear(*[(-int(inv[col,j])%p,a[j]) for j in range(3)]))
        assert not any(row(i))
    # Enforce the x^2 coefficient of C using tau*C[2] = 5 gamma.
    gamma=linear((pow(5,-1,p),mul(t,C[-1])))
    G=shift(gamma,3*n-2)
    F2=plus((1,F2),(-6,times(B,G)),(-1,times(T,G)))
    F3=plus((1,F3),(-2,times(G,B3)),(-1,times(times(G,T),B2)),(-1,times(times(S,G),B)),(1,times(G,G)))
    C.extend([sig,linear((-pow(2,-1,p),mul(t,t)))])
    R.extend([{},linear((pow(4,-1,p),mul(t,t)))])
    eq=[]
    for i in range(2*n-1,6*n+1):
        if i<=4*n:
            E.append(linear((-pow((5-8*n+2*i),-1,p),row(i)[1])))
        a,b,d=row(i)
        assert not a and not b
        if d:eq.append((i,d))
    weights=tuple(range(1,n-1))+(n,2*n-1)
    def wt(m):return sum(i*j for i,j in zip(weights,m))
    assert all(wt(m)==i for i,a in eq for m in a)
    assert all(wt(m)==3*n-2 for m in gamma)
    if want:return weights,eq,gamma,(B,C,E,R)
    return weights,eq,gamma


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



# At target h at least one power product of tau and gamma is nonzero.
TARGET={2:4,3:9,4:14,5:23,6:30,7:38,8:48}


def instance(n,small):
    h=TARGET[n]
    assert any((h-i*n)%(3*n-2)==0 for i in range(h//n+1))
    p,r=prime(n,small)
    w,e,gamma=make(n,r,p)
    assert gamma
    return p,r,h,w,e


if __name__=='__main__':
    assert __debug__
    print('n p r h cols rows rank')
    for n in range(2,8):
        p,r,h,w,e=instance(n,False)
        a,b,c=flint_rank(w,e,p,h)
        print(n,p,r,h,a,b,c,flush=True)
        assert a==c and a>0
