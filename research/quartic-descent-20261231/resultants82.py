"""High-order recursion and independent polynomial rows for the quartic model."""
from flint import fmpq_mpoly_ctx, fmpq

def build(z):
    assert z>=1 and z!=6
    ctx=fmpq_mpoly_ctx.get(("w","L",*("r"+str(i) for i in range(z)),"a"),"lex")
    w,L,*rr,a=ctx.gens()
    zero=ctx.constant(0)
    A=w+15*w**2+72*w**3+144*w**4
    C=A//w
    h=w+60*w**2+768*w**3+4608*w**4+13824*w**5+18432*w**6
    R=w**z+sum(r*w**i for i,r in enumerate(rr))
    val=fmpq(96,z)
    f=a*a-val
    red=lambda p:p%f
    def der(P):return P.derivative("w")
    def co(P):
        d={}
        for idx,v in P.terms():
            d.setdefault(idx[0],{})[(0,)+idx[1:]]=v
        return {i:ctx.from_dict(t) for i,t in d.items()}
    T=der(C)*R-C*der(R)/2
    D=w**2*T
    r,rem=divmod(w**2*R-3*h*D,A)
    assert rem==0 and 2*der(A)*r-6*der(D)*h-2*A*der(r)+2*D*der(h)==0
    # b[i] is the coefficient of w^(z-i) in B=D/A.
    b0=3-fmpq(z,2)
    dc=co(D)
    Ac,hc=co(A),co(h)
    b=[]
    for i in range(2*z):
        b.append((dc.get(4+z-i,zero)-sum(Ac[4-k]*b[i-k] for k in range(1,min(i,3)+1)))/144)
    assert b[0]==b0
    def conv(x, y, i):
        return sum(x[k]*y[i-k] for k in range(i+1))
    b2=[conv(b,b,i) for i in range(2*z)]
    p=[a*b0**2]
    q=[p[0]*fmpq(z,96)]
    assert red(p[0]*q[0])==b0**4
    for i in range(1,2*z):
        e=6*b2[i-4] if i>=4 else zero
        e-=sum((2*i-4*z-3*k)*Ac[4-k]*p[i-k] for k in range(1,min(3,i)+1))
        e-=3*sum(hc[6-k]*q[i-k] for k in range(1,min(5,i)+1))
        g=conv(b2,b2,i)-sum(p[k]*q[i-k] for k in range(1,i))
        lead=144*(2*i-4*z)
        big=3*18432
        inv=a/(144*(2*i-8*z)*val*b0**2)
        p.append(red((p[0]*e-big*g)*inv))
        q.append(red((lead*g-q[0]*e)*inv))
        assert red(lead*p[i]+big*q[i]-e)==0
        assert red(conv(p,q,i)-conv(b2,b2,i))==0
    G=der(D**2//A)+sum(r*w**(2*z-1-i) for i,r in enumerate(q))
    # G here denotes the derivative G', not the original coordinate.
    target=4*der(D)*r-2*D*der(r)-3*h*G-4*L
    rc=co(target)
    K=[]
    for i in range(2*z+7):
        K.append((rc.get(i,zero)-sum((1+3*k-2*i)*Ac[k+1]*K[i-k]
                                for k in range(1,min(3,i)+1)))/(1-2*i))
    k=sum(v*w**i for i,v in enumerate(K))
    diff=co(der(A)*k-2*A*der(k)-target)
    assert all(i in [2*z+7,2*z+8,2*z+9] for i in diff)
    W=red(-der(D)*k+r*G+D*der(k))
    ell,rem=divmod(W,A)
    rows=[diff.get(i,zero) for i in range(2*z+7,2*z+10)]
    rows+= [co(rem).get(i,zero) for i in (1,2,3)]
    assert rem.subs({"w":0})==0
    return ctx,red,rows

def eliminate(z):
    ctx,red,rows=build(z)
    w,L,*rr,a=ctx.gens()
    c=rows[0].derivative("L")
    assert c.is_constant() and c!=0
    print("z",z,"L slope",c)
    ls=-rows[0].subs({"L":0})/c
    aux=rows[2]-rows[2].derivative("L")*rows[0]/c
    aux2=rows[1]-rows[1].derivative("L")*rows[0]/c
    lc=aux.leading_coefficient()/aux2.leading_coefficient()
    lin=aux-lc*aux2
    if z==3:
        u,v,t=rr
        assert lc==-fmpq(101900,603)
        assert lin==-fmpq(63700992,67)*(480*v+256*t**2-512*t+141)
        elim=1
    else:
        assert z==4
        u,v,t,y=rr
        assert lc==fmpq(219432,86635)
        assert lin==-fmpq(10616832,86635)*(
             663552*u+829440*v*y-801792*v+442368*t**2-884736*t*y+470016*t
             +243648*y**2-177984*y-a+22536)
        elim=0
    idx="r"+str(elim)
    rt=-lin.subs({idx:0})/lin.derivative(idx)
    print("remaining relation",lc,lin.factor())
    args=rr.copy()
    args[elim]=rt
    def subs(poly):
        return red(poly.compose(w,ls,*rr,a).compose(w,L,*args,a))
    assert subs(rows[0])==0 and subs(rows[2]-lc*rows[1])==0
    B=list(map(subs,rows[1:2]+rows[3:]))
    keep="r"+str(1-elim)
    assert [int(b.degrees()[3-elim]) for b in B]==[2,3,3,3]
    print("each row",[(len(b),tuple(map(int,b.degrees()))) for b in B])
    T=[red(B[0].resultant(b,keep)) for b in B[1:]]
    print("resultants",[(len(t),tuple(map(int,t.degrees()))) for t in T])
    return ctx,red,T

def three():
    ctx,red,T=eliminate(3)
    w,L,u,v,t,a=ctx.gens()
    from flint import fmpq_poly
    d=fmpq_poly([])
    for p,n in zip(T,[30,30,26]):
        r=red(p*p.compose(w,L,u,v,t,-a))
        assert not any(r.degrees()[i] for i in [0,1,2,3,5])
        assert r.degrees()[4]==n
        h=fmpq_poly([r.to_dict().get((0,0,0,0,i,0),0) for i in range(n+1)])
        d=d.gcd(h)
        print("norm",h.degree(),"gcd",d.degree())
        if n==30 and p==T[1]:
            assert d==1
    assert d==1

from flint import fmpq_mat, fmpz_mat
def rev(p, d):
    out={}
    for m,c in p.terms():
        i=int(m[4])
        j=d-2*i-int(m[5])
        assert j>=0
        out.setdefault((i,j),[0,0])[int(m[6])]=c
    return out
def defect(f,g,h):
    rows=[]
    for d in range(h):
        for pol in (f,g):
            for i in range(12):
                coeff=[pol.get((j-i,k-d),(0,0)) for k in range(h) for j in range(24)]
                rows += [[u for u,v in coeff]+[v for u,v in coeff],
                         [24*v for u,v in coeff]+[u for u,v in coeff]]
    X=fmpq_mat(rows)
    mat,den=X.numer_denom()
    assert mat.nrows()==mat.ncols()==48*h and den>0
    N,k=mat.nullspace()
    assert mat*N==fmpz_mat(mat.nrows(),mat.ncols())
    assert k==N.rank()==mat.ncols()-mat.rank()
    return k

def four():
    ctx,red,T=eliminate(4)
    A0,A1,A2=[rev(p,d) for p,d in zip(T,[27,27,25])]
    for p in T:
        assert tuple(map(int,p.degrees()[:4]))==(0,0,0,0)
        assert p.degrees()[4]==12
    ss=[[int(max(j[5] for j,k in p.terms() if j[4]==i)) for i in range(13)] for p in T]
    assert ss==[list(range(27,2,-2))]*2+[[23,21,20,18,16,14,12,10,9,7,5,3,1]]
    print("degree rows",ss)
    h=defect(A0,A2,3)
    assert h==24
    print("rational block",144,"nullity",h,"bound",12*(27+25)-2*144-h//2)
    from flint import nmod_mpoly_ctx
    from math import isqrt
    P,alpha=1000033,303071
    assert all(P%i for i in range(2,isqrt(P)+1)) and (alpha**2-24)%P==0
    mc=nmod_mpoly_ctx.get(("t","y"),P,"lex")
    def mod(p):
        dic={}
        for m,c in p.terms():
            key=m[4:6]
            dic[key]=(dic.get(key,0)+int(c.p)*pow(int(c.q),-1,P)*alpha**m[-1])%P
        return mc.from_dict(dic)
    M=list(map(mod,T))
    assert all(q.degrees()[0]==12 for q in M)
    U=M[0].resultant(M[2],"t")
    V=M[0].resultant(M[1],"t")
    assert U.degrees()==(0,324) and V.degrees()==(0,324)
    assert U.gcd(V)==1
    print("residue field",P,alpha,"degrees",U.degrees()[1],V.degrees()[1],"gcd 1")

if __name__=="__main__":
    three()
    four()
