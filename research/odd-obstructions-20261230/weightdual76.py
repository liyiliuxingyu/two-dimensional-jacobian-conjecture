"""Independent reversed coefficients and a different prime for G4736--4739."""
from flint import nmod_mat, nmod_mpoly_ctx
import sympy as sy
from functools import cache

def compute(q,p,h):
    N=2*q+1
    K=nmod_mpoly_ctx.get(tuple("z%d"%i for i in range(1,q)),p)
    one,zero=K.constant(1),K.constant(0)
    def mul(a,b,k):
        return sum((a[j]*b[k-j] for j in range(max(k+1-len(b),0),min(len(a),k+1))),zero)
    b=[one,*K.gens()]
    z=[mul(b,b,k) for k in range(N)]
    zsq=[mul(z,z,k) for k in range(2*N-1)]
    L=[zero]
    def half(k):
        return ((1-2*N+k)*h+3)%p
    def expand(k):
        return (1-2*N+k)*mul(L,L,k)+2*half(k)*mul(z,L,k)+k*h*h*zsq[k]
    for k in range(1,N):
        a=expand(k)
        L.append(-a*pow(2*half(k),-1,p))
        assert expand(k)==0
    def linear(k):
        i=k-N
        return (1-2*(N-i))*(L[i]+h*z[i])+3*z[i]
    v=-expand(N)*pow((1-2*N)*h+3,-1,p)
    assert expand(N)+v*linear(N)==0
    return [(k,(expand(k)+v*linear(k)).to_dict()) for k in range(N+1,2*N-1)]

@cache
def columns(q,degree):
    if degree==0:
        return ((0,)*(q-1),)
    if degree<0 or q==1:
        return ()
    return (tuple(m+(0,) for m in columns(q-1,degree))
            +tuple(m[:-1]+(m[-1]+1,) for m in columns(q,degree+1-q)))

def check(q,w,d):
    return [m for m in columns(q,d) if all(x==0 or j in w for j,x in enumerate(m,1))]

def transposed(q,P,p,w,d):
    C=check(q,w,d)
    pos={v:j for j,v in enumerate(C)}
    shifts=[(F,check(q,w,d-k)) for k,F in P]
    n=sum(len(S) for _,S in shifts)
    assert n>=len(C)>0
    A=nmod_mat(len(C),n,p)
    j=0
    for F,S in shifts:
        for t in S:
            for m,a in F.items():
                v=tuple(x+y for x,y in zip(m,t))
                if v in pos:
                    A[pos[v],j]=int(a)
                else:
                    assert any(x and i not in w for i,x in enumerate(v,1))
            j+=1
    r=A.rank()
    assert r==len(C) and j==n,(q,p,d,r,len(C))
    return r

def choose(q):
    N=2*q+1
    for p in sy.primerange(1013,2000):
        hs=sorted({int((3+a)*pow(2*N-1,-1,p)%p)
             for a in sy.sqrt_mod(6*(N+1),p,all_roots=True)})
        if len(hs)==2 and all(((1-2*N+j)*h+3)%p for j in range(N) for h in hs):
            assert all(((1-2*N)*h*h+6*h+3)%p==0 for h in hs)
            return p,hs
    raise ArithmeticError("split prime missing")

for q,dd in [(2,[6]),(3,[11,8]),(4,[18]),(5,[26,15,12]),(6,[34,21,16,15]),(7,[44,27,20,18])]:
    p,hs=choose(q)
    for h in hs:
        P=compute(q,p,h)
        w=list(range(1,q))
        ranks=[]
        for d in dd:
            ranks.append(transposed(q,P,p,w,d))
            w=[j for j in w if d%j]
        assert not w
        print((q,p,h),"ranks",ranks)
