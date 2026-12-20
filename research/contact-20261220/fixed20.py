"""Exact homogeneous exclusions in G306, row A. Run with assertions enabled."""
from pathlib import Path
import sys
from flint import nmod_poly,ctx
import sympy as s
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"square-20261219"))
from fixed19 import pivots, NM, nmod_mpoly_ctx, restrict, mons, rank_at, weight, prime
from late19 import f

if not __debug__:
    raise RuntimeError("Assertions required")

v,w,z=s.symbols("v w z")
A=f(5,z,[1,v,w])
B=f(6,z,[1,v,w])
D=s.cancel(s.resultant(A,B,w)/(-360*(z-2)))
assert s.degree(D,v)==5

# Entries are (irreducibility prime, first pair, second pair, first weight).
# All pairs use the normalized k^2 coefficient v of B/B(0).
CASES={
    (1,5):(43,(1013,573),(1019,280),4),
    (2,1):(11,(1009,721),(1013,145),8),
    (2,4):(17,(1009,900),(1013,361),8),
    (3,5):(43,(1009,89),(1013,773),13),
    (4,5):(53,(1013,79),(1019,851),19),
    (5,5):(67,(1009,590),(1019,231),27),
    (6,5):(29,(1013,715),(1021,267),35),
    (7,5):(29,(1033,367),(1049,1018),43),
    (8,5):(13,(1013,1010),(1021,744),53),
}


def factors(r):
    dx=s.Poly(D.subs(z,s.Rational(4*r+1,3*r+1)),v)
    dx=dx.clear_denoms(convert=True)[1].primitive()[1]
    assert dx.degree()==5
    if r!=2:
        return [dx]
    fs=[s.Poly(7*v-2,v),s.Poly(48020*v**4-66885*v**3+35525*v**2-8526*v+779,v)]
    assert dx in (fs[0]*fs[1],-fs[0]*fs[1])
    return fs


def reduce_poly(h,l):
    assert prime(l) and h.LC()%l
    return nmod_poly([int(x%l) for x in reversed(h.all_coeffs())],l)


def field(h,l):
    n=h.degree()
    assert h.content()==1 and n in (1,4,5)
    if n==1:
        return
    g=reduce_poly(h,l)
    x=nmod_poly([0,1],l)
    assert x.pow_mod(l**n,g)==x
    k=n//(2 if n==4 else 5)
    assert g.gcd(x.pow_mod(l**k,g)-x).degree()==0


def leading(r,l,root):
    p=4*r+1
    q=3*r+1
    params={z:s.Rational(p,q),v:root}
    denominator=A.coeff(w,1).subs(params)
    assert q%l and int(denominator.p)%l
    a0=s.Rational(-A.coeff(w,0).subs(params)/denominator)
    G=[1,1,root,int(a0.p)*pow(int(a0.q),-1,l)%l]
    F=[1]
    for k in range(1,5):
        F.append(sum(G[i]*F[k-i]*(p*i-q*(k-i)) for i in range(1,min(k,3)+1))*pow(q*k,-1,l)%l)
    F=[x*pow(F[-1],-1,l)%l for x in F]
    G=[x*pow(G[-1],-1,l)%l for x in G]
    for k in range(7):
        assert (sum(x*y*(q*i-p*j) for i,x in enumerate(F) for j,y in enumerate(G)
                if i+j==k+1)-int(k==6))%l==0
    return F,G


def recurrence(r,l,ab,stop=None):
    a=4
    b=3
    p=a*r+1
    q=b*r+1
    eps=a-b
    A,B=ab
    ctx=nmod_mpoly_ctx.get(tuple("f"+str(j) for j in range(1,r+2)),l)
    zero=ctx.constant(0)
    F=(zero,)+ctx.gens()
    XX={}; YY={}; R={1:F[r+1]}
    out=[]
    original={}
    for j in range(1,min(6*r+1,stop or 6*r+1)+1):
        nx=max(0,min(a,(p-j)//r+1))
        ny=max(0,min(b,(q-j)//r+1))
        ns=(j-1)//r if (j-1)%r==0 and 2<= (j-1)//r <=6 else 0
        n=nx+ny+int(ns>0)
        M=min(5,(6*r+1-j)//r)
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
            rows[6-ns][-1]=-eps
        if j==r+1:
            rhs[5]=eps*R[1]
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
        if j<=r+1: fix(a-1,0,F[j] if j!=r else zero)
        if j==p: fix(0,0,zero)
        if j==q: fix(nx,0,zero)
        if ns==2:
            fix(nx+b-2,1,zero)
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
    assert len(R)==6
    # C(0)=D(0)=R5, D'(0)=0 and E(0)=R4, using the regularity condition.
    assert XX[r+1][3]==YY[r+1][2]==R[1]
    assert not YY[r][2] and not XX[r][3]
    assert YY[2*r+1][1]==R[2]
    return F,XX,YY,R,out,original


def recheck(r,l,ab,stop,result):
    # Independent substitution in the original determinant in L,w.
    F,X,Y,R,res,orig=result
    a=4
    b=3
    p=a*r+1
    q=b*r+1
    eps=a-b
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
    z={(6,1)+(0,)*n:1}
    for s,g in R.items():
        for e,c in g.to_dict().items():
            assert weight(e)==s*r+1
            z[(6-s,0)+e]=int(c)
    actual=eps*ctx.from_dict(z)-left
    target={(i,6*r+1-j-r*i)+e:int(c) for (j,i),h in orig.items() for e,c in h.to_dict().items()}
    actual={m:int(c) for m,c in actual.to_dict().items() if weight(m[2:])<=stop}
    assert actual==target
    print("direct determinant comparison",len(actual),"terms",flush=True)




def exclude(r,h):
    n=h.degree()
    t,red,red2,d0=CASES[r,n]
    field(h,t)
    print("field degree",n,"irreducible at",t,"r",r,flush=True)
    for l,root in (red,red2):
        assert not reduce_poly(h,l)(root)
        ab=leading(r,l,root)
        print("reduction",l,root,"top",ab,flush=True)
        data=recurrence(r,l,ab)
        recheck(r,l,ab,6*r+1,data)
        active=tuple(i for i in range(1,r+2) if i!=r)
        low=d0
        while active:
            db=restrict(data[4],active)
            for d in range(low, max(6*r+1,d0)+1):
                if all(d%i for i in active):
                    continue
                if rank_at(db,active,d,l):
                    active=tuple(i for i in active if d%i)
                    low=1
                    break
            else:
                raise AssertionError((r,n,l,root,active))
    print("excluded factor",r,n,flush=True)


def run(lo,hi):
    ctx.threads=4
    for r in range(lo,hi+1):
        for h in factors(r):
            exclude(r,h)
        print("excluded r",r,flush=True)


if __name__=="__main__":
    run(1,7)
