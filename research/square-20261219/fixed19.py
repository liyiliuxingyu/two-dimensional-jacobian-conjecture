"""Field and homogeneous rank certificates for specific exponents in the two square systems."""
from functools import lru_cache
from hashlib import sha256
from math import isqrt
import determinant19 as det
from flint import (fmpq_mat as Q, fmpz_mat as M, fmpq_poly, nmod_poly,
                   nmod_mpoly_ctx, nmod_mat as NM)


if not __debug__:
    raise RuntimeError("Assertions required")


# (b,r): (irreducibility prime, primary reduction, second reduction, first weight)
TESTS={
    (4,1):(113,(1009,448),(1019,361),5),
    (4,2):(107,(1013,148),(1033,1016),10),
    (4,3):(307,(1009,518),(1021,599),16),
    (4,4):(241,(1009,640),(1013,537),22),
    (4,5):(199,(1013,955),(1019,208),30),
    (4,6):(109,(1009,106),(1031,19),38),
    (3,2):(139,(1009,313),(1013,296),9),
    (3,4):(113,(1009,253),(1013,324),21),
    (3,6):(467,(1009,399),(1019,334),37),
}


def prime(l):
    return l>=2 and all(l%i for i in range(2,isqrt(l)+1))


def irred(f,l):
    assert prime(l) and f.content()==1
    h=nmod_poly([int(c)%l for c in f.coeffs()],l)
    n=f.degree()
    assert n==h.degree() and n in (15,30)
    u=nmod_poly([0,1],l)
    assert u.pow_mod(l**n,h)==u
    for k in (2,3,5):
        if n%k==0:
            assert h.gcd(u.pow_mod(l**(n//k),h)-u).degree()==0


def scaled(f,p,q):
    return sum(int(v)*p**i*q**(f.degree()-i) for i,v in enumerate(f.coeffs()))


def find(b,r):
    a=11-b
    p=a*r+2
    q=b*r+1
    # Use the weight basis from the determinant certificate, over Q.
    free=[m for d in range(det.maxW+1) for m in det.choices(d)[1]]
    proj={m:[int(h==m) for h in free] for m in free}
    data={k:{h:scaled(f,p,q)*q**(det.rc(k)-f.degree()) for h,f in det.F[k].items()} for k in det.F}
    for d in range(min(det.F),det.maxW+1):
        sel,_,rows,top,_=det.choices(d)
        col=list(proj)+sel
        pos={m:i for i,m in enumerate(col)}
        left=M(len(sel),len(sel))
        right=M(len(sel),len(proj))
        for i,(k,m) in enumerate(rows):
            for h,x in data[k].items():
                j=pos[det.add(m,h)]
                if j<len(proj): right[i,j]=-x
                else: left[i,j-len(proj)]=x
        ee=Q(left).solve(Q(right)*Q(list(proj.values())))
        proj.update(zip(sel,ee.tolist()))
    v,w,x=(1,0,0),(0,1,0),(0,0,1)
    N=len(free)
    V=Q([proj[det.add(m,v)] for m in free])
    L=Q([proj[0,0,0]])
    powers=[]
    for i in range(N+1):
        powers.append(L.tolist()[0])
        L=L*V
    mat=Q(powers[:-1])
    D=Q([powers[-1],proj[w]]+([proj[x]] if b==4 else []))*mat.inv()
    coeff=D.tolist()
    f=fmpq_poly([-c for c in coeff[0]]+[1])
    h=f.numer()
    assert f==V.charpoly() and D*mat==Q([powers[-1],proj[w]]+([proj[x]] if b==4 else []))
    return h, [fmpq_poly(l) for l in coeff[1:]]


def top(b,r,l,root,f,coords):
    assert prime(l) and f.leading_coefficient()%l and f(root)%l==0
    a=11-b
    p=a*r+2
    q=b*r+1
    B=[1,1,root]
    for c in coords:
        den=int(c.denom())
        num=sum(int(z)*root**j for j,z in enumerate(c.numer().coeffs()))
        B.append(num*pow(den,-1,l)%l)
    A=[1]
    for k in range(1,a+1):
        A.append(sum(B[i]*A[k-i]*(p*i-q*(k-i)) for i in range(1,min(k,b)+1))*pow(q*k,-1,l)%l)
    if not A[-1] or not B[-1]:
        raise AssertionError('bad leading term')
    A=[x*pow(A[-1],-1,l)%l for x in A]
    B=[x*pow(B[-1],-1,l)%l for x in B]
    for k in range(11):
        assert (sum(x*y*(q*i-p*j) for i,x in enumerate(A) for j,y in enumerate(B)
                if i+j==k+1)-(a-2*b)*int(k==10))%l==0
    return A,B


def pivots(rows,n,l):
    V={}
    sel=[]
    for j,row in enumerate(rows):
        x=[c%l for c in row]
        for i in range(n):
            if x[i]:
                if i in V:
                    x=[(a-b*x[i])%l for a,b in zip(x,V[i])]
                else:
                    h=pow(x[i],-1,l)
                    V[i]=[v*h%l for v in x]
                    sel.append(j)
                    break
        if len(sel)==n:
            return sel
    raise ArithmeticError("pivot")


def recurrence(b,r,l,ab,stop=None):
    a=11-b
    p=a*r+2
    q=b*r+1
    eps=a-2*b
    A,B=ab
    ctx=nmod_mpoly_ctx.get(tuple("f"+str(j) for j in range(1,r+2)),l)
    zero=ctx.constant(0)
    F=(zero,)+ctx.gens()
    XX={}; YY={}; R={1:F[r+1]}
    out=[]
    original={}
    for j in range(1,min(10*r+2,stop or 10*r+2)+1):
        nx=max(0,min(a,(p-j)//r+1))
        ny=max(0,min(b,(q-j)//r+1))
        ns=(j-1)//r if (j-1)%r==0 and 2<= (j-1)//r <=5 else 0
        n=nx+ny+int(ns>0)
        M=min(9,(10*r+2-j)//r)
        rows=[[0]*n for i in range(M+1)]
        rhs=[zero]*(M+1)
        for i in range(nx):
            for h,y in enumerate(B):
                if i+h:
                    rows[i+h-1][i]+=y*(q*i-(p-j)*h)
        for h in range(ny):
            for i,x in enumerate(A):
                if i+h:
                    rows[i+h-1][nx+h]+=x*((q-j)*i-p*h)
        if ns:
            rows[10-ns][-1]=-2*eps
        if j==r+1:
            rhs[9]=2*eps*R[1]
        if (j-2)%r==0:
            k=(j-2)//r
            for s in range(1,6):
                if 1<=k-s<=5:
                    rhs[10-k]+=eps*R[s]*R[k-s]
        for i in range(max(1,j-q),min(j,p+1)):
            h=j-i
            for u,x in enumerate(XX[i]):
                if not x: continue
                for v,y in enumerate(YY[h]):
                    k=u*(q-h)-v*(p-i)
                    if k and y:
                        rhs[u+v-1]-=k*x*y
        def fix(idx,d,v):
            rr=[0]*n
            rr[idx]=1
            if d: rr[-1]-=d
            rows.append(rr)
            rhs.append(v)
        if j<=r+1: fix(nx+b-1,0,F[j])
        if j in (p,p-q) or (b==3 and j==p-2*q): fix(0,0,zero)
        if j==q: fix(nx,0,zero)
        if ns==2:
            fix(nx+b-2,1,R[1]*F[r])
            fix(a-2,2,2*R[1]*XX[r][a-1])
        if n:
            ids=pivots(rows,n,l)
            blk=NM([rows[i] for i in ids],l)
            assert blk.det()
            inv=blk.inv().tolist()
            sln=[sum((int(x)*rhs[i] for i,x in zip(ids,row) if x),zero) for row in inv]
            if nx: XX[j]=sln[:nx]
            if ny: YY[j]=sln[nx:nx+ny]
            if ns: R[ns]=sln[-1]
        else:
            ids=[]
            sln=[]
        for i,(row,g) in enumerate(zip(rows,rhs)):
            h=g-sum((x*y for x,y in zip(row,sln) if x),zero)
            if i<=M: original[j,i]=h
            if h:
                assert i not in ids
                out.append((j,h))
    return F,XX,YY,R,out,original


def recheck(b,r,l,ab,stop,result):
    # Independent substitution in the original determinant in L,w.
    F,X,Y,R,res,orig=result
    a=11-b
    p=a*r+2
    q=b*r+1
    eps=a-2*b
    n=r+1
    names=("L","w")+tuple("f"+str(i) for i in range(1,n+1))
    ctx=nmod_mpoly_ctx.get(names,l)
    def block(p,j,U):
        data={}
        for i,x in enumerate(U):
            if not j:
                data[(i,p-i*r)+(0,)*n]=x
            else:
                for e,c in x.to_dict().items():
                    assert weight(e)==j
                    data[(i,p-i*r-j)+e]=int(c)
        return ctx.from_dict(data)
    left=ctx.constant(0)
    y=ctx.constant(0)
    for j in range(stop,-1,-1):
        if stop-j<=q:
            y+=block(q,stop-j,Y[stop-j] if j!=stop else ab[1])
        if j<=p:
            x=block(p,j,X[j] if j else ab[0])
            left+=x.derivative(0)*y.derivative(1)-x.derivative(1)*y.derivative(0)
    z={(5,1)+(0,)*n:1}
    for s,g in R.items():
        for e,c in g.to_dict().items():
            assert weight(e)==s*r+1
            z[(5-s,0)+e]=int(c)
    actual=eps*ctx.from_dict(z)**2-left
    target={(i,10*r+2-j-r*i)+e:int(c) for (j,i),h in orig.items() for e,c in h.to_dict().items()}
    actual={m:int(c) for m,c in actual.to_dict().items() if weight(m[2:])<=stop}
    assert actual==target
    print("direct determinant comparison",len(actual),"terms",flush=True)


def weight(e):
    return sum((i+1)*v for i,v in enumerate(e))


@lru_cache(None)
def mons(active,d):
    if not active:
        return [()] if d==0 else []
    k=active[-1]
    return [m+(t,) for t in range(d//k+1) for m in mons(active[:-1],d-t*k)]


def restrict(res,active):
    # This is permitted only after the variables outside active have been proved zero.
    U=set(active)
    out=[]
    for j,f in res:
        ts=[]
        for m,x in f.to_dict().items():
            assert weight(m)==j
            if all(not v or i in U for i,v in enumerate(m,1)):
                ts.append((tuple(m[i-1] for i in active),int(x)))
        if ts:
            out.append((j,ts))
    return out


def rank_at(data,active,d,l):
    rows=sum(len(mons(active,d-j)) for j,f in data if j<=d)
    cols=len(mons(active,d))
    if rows<cols or cols==0:
        return False
    pos={m:i for i,m in enumerate(mons(active,d))}
    A=NM(rows,cols,l)
    r=0
    for j,ts in data:
        if j>d:
            continue
        for n in mons(active,d-j):
            for m,x in ts:
                A[r,pos[tuple(a+b for a,b in zip(m,n))]]=x
            r+=1
    assert r==rows
    rank=A.rank()
    if rank==cols:
        print(active,"weight",d,"matrix",rows,cols,"rank",rank,flush=True)
        return True
    return False


def cover(res,k,d0,l):
    active=tuple(range(1,k+1))
    low=d0
    while active:
        data=restrict(res,active)
        for d in range(low,d0+1):
            if all(d%i for i in active):
                continue
            if rank_at(data,active,d,l):
                active=tuple(i for i in active if d%i)
                low=1
                break
        else:
            raise AssertionError(("incomplete",active))


def fixed(b,r,params,both=True):
    t,red,red2,d=params
    f,g=find(b,r)
    irred(f,t)
    digest=sha256(str([f]+g).encode()).hexdigest()
    print("leading",b,r,"degree",f.degree(),"irreducible at",t,digest,flush=True)
    for l,root in ([red,red2] if both else [red]):
        ab=top(b,r,l,root,f,g)
        print("field",l,"root",root,"top",ab,flush=True)
        stop=max(d,5*r+1)
        data=recurrence(b,r,l,ab,stop)
        assert len(data[3])==5
        if (l,root)==red2:
            recheck(b,r,l,ab,stop,data)
        cover(data[4],r+1,d,l)
    print("excluded",b,r,flush=True)


if __name__=="__main__":
    for b in (4,3):
        det.configure(b)
        for (k,r),params in TESTS.items():
            if b==k:
                fixed(b,r,params)
