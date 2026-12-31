"""Independent shifted equations and full-column-rank certificates for z=3,4,5."""
from flint import fmpq_mpoly_ctx, fmpq
def weighted(z, extra=False, diagnostic=False):
    assert z in (3,4,5) and (not extra or z==5)
    # Keep r_z homogeneous.  The high product row determines three terms.
    names=["w","L"]+["r"+str(i) for i in range(z+1)]+["g"+str(i) for i in range(2*z-3)]+["a"]
    ctx=fmpq_mpoly_ctx.get(tuple(names),"lex")
    w,L,*D,a=ctx.gens()
    rr=D[:z+1]
    gg=D[z+1:]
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
    for i in (1,2):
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
    assert all(coef(qtop-gtop*C**2)(i)==0 for i in range(m-2,m+1))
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
    # Eliminate the first two free columns over Q, then retain any compatibility.
    cuts=[]
    for idx in [0,1]:
        v="g"+str(idx)
        pivot=next(e for e in eq if e.derivative(v)!=0)
        eq.remove(pivot)
        slope=pivot.derivative(v)
        assert slope.is_constant()
        def reduce(e):
            d=e.derivative(v)
            assert d.is_constant()
            return e-pivot*d/slope
        P=P-pivot*P.derivative(v)/slope
        Q=Q-pivot*Q.derivative(v)/slope
        eq=[reduce(e) for e in eq]
        cuts.append(v)
    eq=[red(t) for t in eq if t!=0]
    assert len(eq)==1
    assert all(v.derivative("L")==0 for v in eq)
    out=[(2,e) for e in eq]
    prod=red(P*Q-pprod+4*L*coef(Q)(0)*C**4)
    assert coef(prod)(0)==0
    # Also use polynomiality of the fourth row, independently from the product.
    if extra or diagnostic:
        r,rem=divmod(w**2*R-3*h*w*B,A)
        assert rem==0
        k,rem=divmod(P-2*r*C*B-3*h*B**2,C**2)
        if diagnostic:print('remainder terms',z,len(rem))
        assert (rem%eq[0] if eq else rem)==0
        G,rem=divmod(Q+der(M)*C-M*der(C),C**2)
        assert rem==0
        W=red(-der(w*B)*k+r*G+w*B*der(k))
        E=coef(W%A)
        if extra:
            out.extend((3,E(i)) for i in range(1,4))
    E=coef(prod)
    out.extend((4,E(i)) for i in range(1,n+m+1) if E(i)!=0)
    if extra and not diagnostic:
        # The high product, after substituting the first three high P terms.
        Pnew=P
        for i,p in enumerate(ps):
            diff=red(p-coef(P)(n-i))
            assert (diff%eq[0] if eq else diff)==0
            Pnew+=diff*w**(n-i)
        W1=coef(red(Pnew*Q-pprod))
        for i in [3,4,5]:
            F=W1(n+m-i)
            if i==3:
                assert F%top==0
                assert F%(top**2)!=0
                out.append((3,F//top))
                u=F//top
            elif i==4:
                g=F%top
                b=u%top
                assert b
                assert len(b)==1 and len(g)==1
                rrat=g.leading_coefficient()/b.leading_coefficient()
                assert rrat==fmpq(1609,798)
                e=red(F-rrat*rr[-2]*u)
                assert e%top==0
                out.append((3,e//top))
                uu=e//top
            else:
                fac=(F%top).derivative("g6").leading_coefficient()/(uu%top).derivative("g6").leading_coefficient()
                assert fac==fmpq(1016400,501733)
                G=red(F-fac*rr[-2]*uu)
                theta=(G%top).leading_coefficient()/eq[0].leading_coefficient()
                assert theta==-fmpq(41795215,263566365696)
                G=red(G-rr[-2]**2*eq[0]*a*theta)
                H,rem=divmod((G%top),u%top)
                assert rem==0 and H==fmpq(556967,184849)*rr[3]+fmpq(9710855,9532927)*rr[4]
                assert red(G-H*u)%top==0
                H5=red(G-H*u)//top
                out.append((3,H5))
    active=[(i,2 if nm[0] in ("L","g") else 1) for i,nm in enumerate(names)
                       if nm not in cuts and nm not in ("w","a")]
    assert all(sum(m[i]*h for i,h in active)==d and
         all(m[names.index(k)]==0 for k in cuts) for d,u in out for m,v in u.terms())
    return ctx,active,out

from flint import nmod_mat
from functools import lru_cache
@lru_cache(None)
def mons(weights,k):
    if k==0:return [(0,)*len(weights)]
    if not weights or k<0:return []
    return [(i,)+m for i in range(k//weights[0]+1) for m in mons(weights[1:],k-i*weights[0])]

from math import isqrt
from itertools import combinations
def assemble(z,k,p,extra,diagnostic=False):
    ctx,ac,E=weighted(z,extra,diagnostic)
    assert all(p%i for i in range(2,isqrt(p)+1))
    assert isqrt(96*z)**2!=96*z
    alpha=next(x for x in range(1,p) if (z*x*x-96)%p==0)
    wt=tuple(i[1] for i in ac)
    def image(f):
        out={}
        for m,c in f.terms():
            assert m[-1] in (0,1) and m[0]==0
            key=tuple(int(m[i]) for i,d in ac)
            out[key]=(out.get(key,0)+int(c.p)*pow(int(c.q),-1,p)*alpha**int(m[-1]))%p
        return [(m,c) for m,c in out.items() if c]
    eq=[(d,image(f)) for d,f in E]
    col={t:i for i,t in enumerate(mons(wt,k))}
    assert len(col)==len(mons(wt,k))
    rows=sum(len(mons(wt,k-d)) for d,f in eq)
    M=nmod_mat(rows,len(col),p)
    r=0
    for d,f in eq:
        for v in mons(wt,k-d):
            for t,c in f:
                ix=tuple(x+y for x,y in zip(v,t))
                M[r,col[ix]]=c
            r+=1
    assert r==rows
    names=tuple(ctx.names()[i] for i,d in ac)
    print("data",z,k,p,alpha,names)
    print("rows by weight",[sum(d==j for d,f in eq) for j in (2,3,4)],rows,len(col))
    return M,col,wt,names

def direct(z,k,p,extra,shape):
    M,_,_,_=assemble(z,k,p,extra)
    assert (M.nrows(),M.ncols())==shape
    r=M.rank()
    print("full rank",r)
    assert r==M.ncols()

def joined():
    p=65537
    M,col,wt,names=assemble(5,7,p,True)
    assert (M.nrows(),M.ncols())==(5388,3816)
    N,q=M.nullspace()
    print("kernel",q)
    assert q==516
    # Each column index is a monomial of weight seven. A candidate normalized
    # point gives five vectors, indexed by the monomials in labels below.
    labels=["r5","L","g2","g3","g4"]
    shifts=[]
    for label in labels:
        i=names.index(label)
        shifts.append(tuple(2//w if j==i else 0 for j,w in enumerate(wt)))
    low=mons(wt,5)
    mv=[[col[tuple(x+y for x,y in zip(u,t))] for t in shifts] for u in low]
    E=nmod_mat(10*len(mv),5*q,p)
    r=0
    for a,b in combinations(range(5),2):
        for v in mv:
            for j in range(q):
                E[r,a*q+j]=N[v[b],j]
                E[r,b*q+j]=-N[v[a],j]
            r+=1
    assert r==7140 and E.ncols()==2580
    rank=E.rank()
    print("joined",r,E.ncols(),rank)
    assert rank==E.ncols()

if __name__=="__main__":
    import sys
    if sys.argv[1:]==["--full-eight"]:
        direct(5,8,65537,True,(15008,8007))
    elif sys.argv[1:]==["--diagnostics"]:
        weighted(3,False,True)
        for z,k,p,rank in [(4,7,1000033,1166),(5,7,65537,2928),(5,8,65537,7454)]:
            M,_,_,_=assemble(z,k,p,z==5,True)
            rr=M.rank()
            assert rr==rank
            print("diagnostic",rr,"lack",M.ncols()-rr)
    else:
        assert len(sys.argv)==1
        direct(3,6,1000033,False,(358,188))
        direct(4,8,1000033,False,(4720,2370))
        joined()
