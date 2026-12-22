"""G151b. Weighted homogeneous row ranks after exact coefficient elimination."""
import sympy as s
from sympy.polys.rings import ring
from flint import nmod_mat
import flint
prime=1151
def profiles(n,lam):
    R,*v=ring(','.join('a'+str(i) for i in [0,*range(2,n)]),s.GF(prime))
    E=[v[0],R.zero]+v[1:]+[R.one]
    eta=E[0]; D=[R.zero]*(2*n+1)
    D[0]=-eta**2/4;D[-1]=R(lam)
    def mul(A,B):
        c=[R.zero]*(len(A)+len(B)-1)
        for i,x in enumerate(A):
            for j,y in enumerate(B):c[i+j]+=x*y
        return c
    H=mul(E,E); K=mul(H,E); L=mul(H,H)
    def dot(A,B,k):
        return sum((A[i]*B[k-i] for i in range(max(0,k+1-len(B)),min(len(A),k+1))),R.zero)
    def at(A,k):return A[k] if 0<=k<len(A) else R.zero
    def f(k):
        return ((k-3)*dot(D,D,k)+D[1]*at(D,k-1)
            +3*(dot(H,D,k)-eta*dot(E,D,k))/2
            -3*L[k]/16+3*eta*at(K,k)/8-3*D[1]*at(H,k-1)/4
            -eta*D[2]*at(E,k-2)/2-(D[1]*D[2] if k==3 else R.zero))
    assert not f(4*n)
    for i in range(2*n-1,0,-1):
        k=i+2*n
        r=f(k)
        D[i]=R.one
        a=f(k)-r
        assert a and a.is_ground
        expected = ((4*n+2*i-6)*lam + s.Rational(3,2) if i>1
                    else (4*n-3)*lam + s.Rational(3,4))
        assert a == R(int(expected.p)*pow(int(expected.q),-1,prime))
        D[i]=-r/a.const()
        assert not f(k)
    assert not any(f(j) for j in range(4))
    weights=[n,*range(n-2,0,-1)]
    eqs=[]
    for k in range(4,2*n+1):
        side={a:int(c) for a,c in f(k).items() if c}
        assert all(sum(i*j for i,j in zip(a,weights))==4*n-k for a in side)
        eqs.append((4*n-k,side))
    return weights,eqs


from functools import lru_cache
def matrix(n,lam):
    weights,eqs=profiles(n,lam)
    @lru_cache(None)
    def basis(d,k=0):
        if k==len(weights):return [()] if d==0 else []
        return [(i,)+a for i in range(d//weights[k]+1)
                for a in basis(d-i*weights[k],k+1)]
    def rank(d):
        cols={x:i for i,x in enumerate(basis(d))}
        nr=sum(len(basis(d-w)) for w,_ in eqs)
        A=nmod_mat(nr,len(cols),prime)
        row=0
        for weight,eq in eqs:
            for b in basis(d-weight):
                for a,c in eq.items():
                    A[row,cols[tuple(i+j for i,j in zip(a,b))]]=c
                row+=1
        assert row==nr
        rank_value=A.rank()
        print("n",n,"lambda",lam,"weight",d,"rows",nr,"columns",len(cols),
              "rank",rank_value,flush=True)
        assert len(cols)==rank_value
    targets={2:[4],4:[16,18],5:[24,25],6:[36],7:[40,42]}[n]
    assert all(any(d%w==0 for d in targets) for w in weights)
    for d in targets:
        rank(d)


print("python-flint",flint.__version__,"prime",prime)
assert s.isprime(prime)
for n in (2,4,5,6,7):
    roots=[a for a in range(prime) if (16*(4*n-3)*a**2+24*a-3)%prime==0]
    assert len(roots)==2
    for lam in roots:
        matrix(n,lam)
