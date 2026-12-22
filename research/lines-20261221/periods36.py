"""G938--939. A check using moments independently of the third coefficient."""
from flint import nmod_mpoly_ctx,nmod_mat
from math import comb

def compute(m,q):
    p=2*m-1
    N=2*m+3
    ring=nmod_mpoly_ctx.get(("x","y","z"),q)
    x,y,z=ring.gens()
    O=x*0
    I=O+1
    inv=lambda i:pow(i,-1,q)
    xi=-(2*m**3-m*m-8*m+1)*inv(2*m*(2*m*m+2*m-3))%q
    def D0(v):return v*((v+inv(2))*x*x+2*z)
    def D1(v):return (2*v*(v+m)+m-1)*x+2*(v+(m-1)*inv(p))*y
    def D2(v):return ((v-m-1)*(v-xi))%q
    s=[I]
    def get(A,i):return A[i] if 0<=i<len(A) else O
    for i in range(1,N+1):
        v=m+1-i
        s.append(-inv(D2(v))*(D1(v+1)*s[-1]+D0(v+2)*get(s,i-2)))
    def coef(A,B,i):
        return sum((A[j]*B[i-j] for j in range(max(0,i+1-len(B)),min(i+1,len(A)))),O)
    def mul(A,B,K):
        return [coef(A,B,i) for i in range(min(K+1,len(A)+len(B)-1))]
    A=mul(s,s,N)
    # W^(-N-1) L and W^(-1) h, as series in 1/W
    L=[((inv(m)-N+i)*get(A,i)-(N+1-i)*get(A,i-1)*x)*inv(2) for i in range(N+2)]
    B=[-2*e for e in L]
    K=3*m+5
    h=[]
    for i in range(K+1):
        h.append(get(L,i)-sum((A[j]*h[i-j] for j in range(1,min(N,i)+1)),O))
    C=mul(L,h,N+2)
    C[N+1]=O # additive constant
    C[N+2]=-z*A[N]
    assert not L[-1]
    eq=[]
    def put(d,V):
        assert V
        out={tuple(int(j) for j in a):int(b) for a,b in V.to_dict().items()}
        assert all(i+j+2*k==d for i,j,k in out)
        eq.append((d,out))
    # H and H1 track even and odd powers of h/W.
    H=[I]
    H1=h
    h2=mul(h,h,K)
    b=d=O
    for i in range(m+1):
        u=comb(m,i)*(-z)**(m-i)
        b+=u*inv(2*i+1)*get(H1,2*i+1-m)
        H=mul(H,h2,K)
        j=m+5+2*i
        d+=u*(inv(2*i+1)*coef(C,H1,j)+inv(2*i+2)*(coef(B,H,j)-get(B,m+3)*z**(i+1)))
        H1=mul(H1,h2,K)
        d+=u*inv(2*i+3)*coef(A,H1,j)
    put(m+1,b)
    put(m+4,C[m+4]+z*A[m+2]*inv(N))
    put(K,d)
    put(3*m+8,coef(C,C,3*m+8)+z*inv(N)*(coef(B,B,3*m+6)+2*coef(A,C,3*m+6))
        +3*z*z*inv(N*(N+2))*coef(A,A,3*m+4))
    return eq

def rank(e,H,p):
    def mons(k):
        return [(k-j-2*l,j,l) for l in range(k//2+1) for j in range(k+1-2*l)]
    I={m:i for i,m in enumerate(mons(H))}
    r=sum(len(mons(H-d)) for d,c in e if c)
    C=nmod_mat(r,len(I),p)
    ix=0
    for d,c in e:
        if not c:continue
        for i,j,k in mons(H-d):
            for (a,b,t),v in c.items():
                C[ix,I[a+i,b+j,t+k]]=v
            ix+=1
    assert r==ix
    rk=C.rank()
    return len(I)-rk,len(I),r


if __name__=="__main__":
    from sympy import isprime
    assert __debug__
    q=1000003
    assert isprime(q)
    print("prime",q)
    print("m weight cols rows rank")
    for m in range(2,10):
        e=compute(m,q)
        H=4*m+8
        d,c,r=rank(e,H,q)
        print(m,H,c,r,c-d,flush=True)
        assert d==0
