"""Two levels of compatible products for j=2, z=7. All linear algebra is over exact fields."""
from flint import fmpq_mpoly_ctx, fmpq
def weighted(z):
    assert z==7
    # Keep r_z homogeneous.  The high product row determines six terms.
    names=["w","L"]+["r"+str(i) for i in range(z+1)]+["g"+str(i) for i in range(2*z-6)]+["a"]
    ctx=fmpq_mpoly_ctx.get(tuple(names),"lex")
    w,L,*D,a=ctx.gens()
    rr=D[:z+1]
    gg=D[z+1:]
    rr[6]=ctx.constant(0)
    top=rr[-1]
    c=lambda i:ctx.constant(i)
    C=1+15*w+72*w**2+144*w**3
    h=w+60*w**2+768*w**3+4608*w**4+13824*w**5+18432*w**6
    A=w*C
    der=lambda f:f.derivative("w")
    def coef(f):
        out={}
        for m,v in f.terms():
            out.setdefault(int(m[0]),{})[(0,)+m[1:]]=v
        dic={i:ctx.from_dict(d) for i,d in out.items()}
        return lambda i:dic.get(i,c(0))
    red=lambda f:f%(a**2-fmpq(96,z))
    R=sum(r*w**i for i,r in enumerate(rr))
    T=der(C)*R-C*der(R)/2
    M=w**3*T**2
    B=w*T
    pprod=w**5*T**4-4*L*C**2*B**2
    linR=6*M-4*L*C**2
    S=coef(pprod)
    sa=coef(C)
    sh=coef(h)
    n=2*z+8
    m=2*z+5
    P0=a*(144*(3-fmpq(z,2))*top)**2
    Q0=z*P0/96
    ps=[P0]
    qs=[Q0]
    assert red(P0*Q0-S(n+m))==0
    for i in range(1,6):
        rhs=coef(linR)(n+3-i)
        rhs-=sum((2*i-4*z-7*k)*sa(3-k)*ps[i-k]+3*sh(6-k)*qs[i-k] for k in range(1,i+1))
        corr=S(n+m-i)-sum(ps[k]*qs[i-k] for k in range(1,i))
        # Solve the pair, dividing out the common r_z^2 only after exact reduction.
        slope=144*(2*i-4*z)
        det=red((slope*P0-3*18432*Q0)*a)
        p,rem1=divmod(red(a*(P0*rhs-3*18432*corr)),det)
        q,rem2=divmod(red(a*(slope*corr-Q0*rhs)),det)
        assert rem1==rem2==0
        ps.append(p)
        qs.append(q)
        assert red(slope*p+3*18432*q-rhs)==0
        assert red(sum(ps[k]*qs[i-k] for k in range(i+1))-S(n+m-i))==0
    qtop=sum(v*w**(m-i) for i,v in enumerate(qs))
    gtop=qtop//(C**2)
    assert all(coef(qtop-gtop*C**2)(i)==0 for i in range(m-5,m+1))
    Q=(gtop+sum(g*w**i for i,g in enumerate(gg)))*C**2+(M*der(C)-der(M)*C)%(C**2)
    rhs=coef(linR-3*h*Q)
    P=c(0)
    px=[]
    for i in range(n+1):
        pi=(rhs(i)-sum((1-2*i+7*k)*sa(k)*px[i-k] for k in range(1,min(i,3)+1)))/(1-2*i)
        P+=pi*w**i
        px.append(pi)
    op=(C+5*w*der(C))*P-2*w*C*der(P)+3*h*Q-linR
    assert op%w**(n+1)==0 and op.degrees()[0]<=n+3
    eq=[coef(op)(i) for i in range(n+1,n+4)]
    # Eliminate g0, g1 and g7 by exact rational pivots.
    cuts=["r6"]
    for idx in [0,1,7]:
        v="g"+str(idx)
        pivot=next(e for e in eq if e.derivative(v)!=0)
        eq.remove(pivot)
        slope=pivot.derivative(v)
        assert slope.is_constant()
        print('pivot',idx,slope)
        def reduce(e):
            d=e.derivative(v)
            assert d.is_constant()
            return e-pivot*d/slope
        P=P-pivot*P.derivative(v)/slope
        Q=Q-pivot*Q.derivative(v)/slope
        eq=[reduce(e) for e in eq]
        cuts.append(v)
    eq=[red(t) for t in eq if t!=0]
    assert len(eq)==0
    out=[]
    assert red((C+5*w*der(C))*P-2*w*C*der(P)+3*h*Q-linR)==0
    prod=red(P*Q-pprod+4*L*coef(Q)(0)*C**4)
    assert coef(prod)(0)==0
    # Also use polynomiality of the fourth row, independently from the product.
    r,rem=divmod(w**2*R-3*h*w*B,A)
    assert rem==0
    k,rem=divmod(P-2*r*C*B-3*h*B**2,C**2)
    assert rem==0
    G,rem=divmod(Q+der(M)*C-M*der(C),C**2)
    assert rem==0
    W=red(-der(w*B)*k+r*G+w*B*der(k))
    E=coef(W%A)
    out.extend((3,E(i)) for i in range(1,4))
    assert all(coef(P)(n-i)==ps[i] and coef(Q)(m-i)==qs[i] for i in range(6))
    E=coef(prod)
    out.extend((4,E(i)) for i in range(1,n+m+1) if E(i)!=0)
    active=[(i,2 if nm[0] in ("L","g") else 1) for i,nm in enumerate(names)
                       if nm not in cuts and nm not in ("w","a")]
    assert all(sum(m[i]*h for i,h in active)==d and
         all(m[names.index(k)]==0 for k in cuts) for d,u in out for m,v in u.terms())
    assert len(out)==38 and all(E(i)!=0 for i in range(1,36))
    return ctx,active,out

def allsat(ctx,active,out,limit=6,z=7,verbose=False):
    w,L,*rr,a=ctx.gens()
    top=rr[z]
    t=ctx.names().index("r"+str(z))
    val=fmpq(96,z)
    def red(p):return p%(a**2-val)
    def lead(p):
        return max(p.terms(), key=lambda x:(-x[0][t],x[0]))
    def add(basis,f):
        while f:
            ix,v=lead(f)
            if ix not in basis:
                basis[ix]=f/v
                return True
            f=f-v*basis[ix]
        return False
    def addk(basis,f):
        if not add(basis,f):return False
        assert add(basis,red(f*a))
        return True
    X=[ctx.gens()[i] for i,d in active if d==1]
    quartics=[p for d,p in out if d==4][::-1][:limit]
    cubics=[p for d,p in out if d==3]
    b3,b4={},{}
    for q in cubics:assert addk(b3,q)
    n=0
    while 1:
        for q in cubics[n:]:
            for x in X:addk(b4,q*x)
        if n==0:
            for h in quartics:addk(b4,h)
        n=len(cubics)
        for ix,g in b4.items():
            if ix[t] and addk(b3,g//top):
                assert g%top==0
                cubics.append(g//top)
        if verbose:print("basis",n,len(b4)//2,len(cubics),sum(1 for ix in b3 if ix[t]))
        if len(cubics)==n:break
    return cubics,b3,b4
from flint import nmod_mat
from functools import lru_cache
@lru_cache(None)
def mons(weights,k):
    if k==0:return [(0,)*len(weights)]
    if not weights or k<0:return []
    return [(i,)+m for i in range(k//weights[0]+1) for m in mons(weights[1:],k-i*weights[0])]

def system7(p=65537,a=8305):
    from math import isqrt
    assert all(p%i for i in range(2,isqrt(p)+1))
    assert 7*a*a%p==96 and isqrt(7*96)**2!=7*96
    ct,ac,eq=weighted(7)
    cub,_,_=allsat(ct,ac,eq,10,verbose=True)
    assert len(cub)==10
    wt=tuple(d for j,d in ac)
    assert [ct.names()[i] for i,_ in ac]==['L','r0','r1','r2','r3','r4','r5','r7','g2','g3','g4','g5','g6']
    assert all(sum(m[i]*h for i,h in ac)==3 and m[0]==0 and m[8]==0 and m[10]==m[11]==m[17]==0 and m[-1]<=1 for f in cub for m,c in f.terms())
    def image(f):
        out={}
        for m,c in f.terms():
            key=tuple(int(m[i]) for i,d in ac)
            out[key]=(out.get(key,0)+int(c.p)*pow(int(c.q),-1,p)*a**int(m[-1]))%p
        return [(m,c) for m,c in out.items() if c]
    S=[(3,image(g)) for g in cub]+[(4,image(g)) for d,g in eq if d==4]
    A=mat7(S,wt,4,p)
    T=A.transpose()
    T,r=T.rref(inplace=True)
    piv=[]
    pos=0
    for i in range(r):
        while T[i,pos]==0:pos+=1
        piv.append(pos)
        pos+=1
    keep=[j-70 for j in piv if j>=70]
    assert keep==list(range(17))
    print("selected",keep,"rank",r)
    return wt,S[:10]+[S[10+i] for i in keep]
def mat7(S,wt,k,p):
    col={t:i for i,t in enumerate(mons(wt,k))}
    n=sum(len(mons(wt,k-d)) for d,g in S)
    M=nmod_mat(n,len(col),p)
    r=0
    for d,g in S:
        for v in mons(wt,k-d):
            for t,c in g:
                ix=tuple(x+y for x,y in zip(v,t))
                M[r,col[ix]]=c
            r+=1
    assert r==n
    return M
import numpy as np
from itertools import combinations
def residue(A,p):
    return nmod_mat(A.tolist(),p)
def as_array(M):
    return np.array(M.tolist(),dtype=np.int64)
def kernel(M,p):
    E,r=M.rref(inplace=True)
    piv=[]
    j=0
    for i in range(r):
        while E[i,j]==0:j+=1
        piv.append(j)
        j+=1
    free=sorted(set(range(E.ncols()))-set(piv))
    N=np.zeros((E.ncols(),len(free)),dtype=np.int64)
    N[free]=np.eye(len(free),dtype=np.int64)
    for i,j in enumerate(piv):
        N[j]=[int(E[i,k]) for k in free]
    N[piv]=(-N[piv])%p
    return free,N
def stage7(p=65537,alpha=8305):
    wt,S=system7(p,alpha)
    L=mons(wt,6)
    D,r=mat7(S,wt,6,p).rref(inplace=True)
    piv=[]
    j=0
    for i in range(r):
        while D[i,j]==0:j+=1
        piv.append(j)
        j+=1
    used=set(piv)
    low=[v for i,v in enumerate(L) if i not in used]
    free,N=kernel(mat7(S,wt,7,p),p)
    assert len(low)==1073 and len(free)==1130
    assert N.shape==(6644,1130)
    print("kernel7",len(low),len(free),flush=True)
    idx={m:i for i,m in enumerate(mons(wt,7))}
    indices=[i for i,w in enumerate(wt) if w==1]
    def shifts(j):
        return [idx[tuple(x+int(i==j) for i,x in enumerate(m))] for m in low]
    F=[N[shifts(j)] for j in indices]
    print("individual",[residue(f,p).rank() for f in F],flush=True)
    return F

def mm(a,b,p):
    return as_array(residue(a,p)*residue(b,p))
def compare(F,p):
    e=len(F)
    d,n=F[0].shape
    sel=None
    for i in range(e):
        M,r=residue(F[i],p).rref(inplace=True)
        if r==d:
            sel=i
            break
    assert sel==0
    piv=[]
    j=0
    for i in range(r):
        while M[i,j]==0:j+=1
        piv.append(j)
        j+=1
    Free=sorted(set(range(n))-set(piv))
    inv=as_array(residue(F[sel][:,piv],p).inv())
    V=np.zeros((n,len(Free)),dtype=np.int64)
    V[piv]=(-mm(inv,F[sel][:,Free],p))%p
    V[Free]=np.eye(len(Free),dtype=np.int64)
    X=[np.zeros((n,n),dtype=np.int64) for i in F]
    rem=[i for i in range(e) if i!=sel]
    for i in rem:
        X[i][piv]=mm(inv,F[i],p)
    X[sel]=np.eye(n,dtype=np.int64)
    L=n+len(Free)*(e-1)
    block=[np.zeros((n,L),dtype=np.int64) for i in F]
    for i in range(e):
        block[i][:,:n]=X[i]
    for j,i in enumerate(rem):
        block[i][:,n+j*len(Free):n+(j+1)*len(Free)]=V
    return block
def further(F,B,p,s):
    r=len(B)
    L=B[0].shape[1]
    # For the chosen anchor block the other equations hold identically.
    indices=range(1,r)
    hs=[]
    for i,j in combinations(indices,2):
        hs.append((mm(F[i][:s],B[j],p)-mm(F[j][:s],B[i],p))%p)
    H=np.concatenate(hs)
    print("compare",F[0].shape,B[0].shape,H.shape,flush=True)
    _,C=kernel(residue(H,p),p)
    h=C.shape[1]
    print("null",h,flush=True)
    assert H.shape==(3000,1472) and h==54
    D=[mm(U,C,p) for U in B]
    print("projections",[residue(v,p).rank() for v in D])
    # D[0], D[1], D[6] correspond to r0, r1 and r7.  The third copy is
    # necessary in the argument below, since r0 and r1 might both vanish.
    pair=residue(np.concatenate([D[0],-D[1]],axis=1)%p,p)
    assert pair.rank()==108
    Z=np.zeros_like(D[0])
    joined=np.block([[D[1],-D[0],Z],[D[6],Z,-D[0]]])%p
    last=residue(joined,p).rank()
    print("two",pair.rank(),"three",joined.shape,last)
    assert last==162
    print("using r0 and r7",residue(np.concatenate((D[0],D[6]),axis=1),p).rank())

if __name__=="__main__":
    p=65537
    F=stage7()
    B=compare(F,p)
    further(F,B,p,200)
