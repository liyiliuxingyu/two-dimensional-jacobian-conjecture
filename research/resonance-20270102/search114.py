"""Optional Macaulay search for (19,12) using python-flint. No input files are modified."""
from functools import lru_cache
from pathlib import Path
from collections import defaultdict
P=31
def value(m,j):return (m//(64**(j-2)))%64
@lru_cache(None)
def wt(m):return sum(j*value(m,j) for j in range(2,6))
@lru_cache(None)
def monomials(d,n=5):
    if d<0:return ()
    if n==1:return (0,) if not d else ()
    return monomials(d,n-1)+tuple(x+64**(n-2) for x in monomials(d-n,n))

def terms():
    c=19*pow(12,-1,P)%P
    gvars=[0,0,1,64,4096,262144]
    h=[{0:1}]
    for i in range(1,13):
        r=defaultdict(int)
        for j in range(1,min(i,5)+1):
            y=gvars[j]
            for m,z in h[i-j].items():
                r[m+y]+=((c+1)*j-i)*z
        h.append({m:z*pow(i,-1,P)%P for m,z in r.items() if z%P})
    return h[9:]
def quotient():
    # Order by decreasing weight, then increasing code.
    L=terms()
    B=[]
    piv={}
    ranks=[]
    for d in range(34):
        prev=len(piv)
        for j,f in enumerate(L,9):
            for x in monomials(d-j):
                q={m+x:a for m,a in f.items()}
                while any(wt(m)==d for m in q):
                    t=min(m for m in q if wt(m)==d)
                    if t not in piv:
                        inv=pow(q[t],-1,P)
                        piv[t]={m:z*inv%P for m,z in q.items()}
                        break
                    a=q[t]
                    for m,z in piv[t].items():
                        b=(q.get(m,0)-a*z)%P
                        if b:q[m]=b
                        else:q.pop(m,None)
        r=[m for m in monomials(d) if m not in piv]
        ranks.append(len(r))
        B.extend(r)
    assert len(B)==99 and ranks[29:]==[0]*5 and B[0]==0
    print("quotient ranks",*ranks)
    R={}
    import flint as fl
    for d in range(34):
        for m in sorted(monomials(d),reverse=True):
            if m not in piv:
                R[m]=fl.nmod_poly([0]*B.index(m)+[1],P)
            else:
                r=fl.nmod_poly([],P)
                for v,z in piv[m].items():
                    if v!=m:r=r-R[v]*z
                R[m]=r
    def row(v):return list(map(int,v.coeffs()))+[0]*(99-len(v))
    M=[fl.nmod_mat([row(R[m+64**j]) for m in B],P) for j in range(4)]
    for i,A in enumerate(M):
        for H in M[:i]:assert A*H==H*A
    return B,M
def sep():
    import flint as fl
    B,M=quotient()
    for shift in range(P):
        A=M[0]+M[1]*shift
        f=A.charpoly()
        if f.gcd(f.derivative()).degree()==0:break
    else:raise ValueError("separator")
    V=fl.nmod_mat([[1]+[0]*98],P)
    K=[]
    for i in range(99):
        K.append(list(map(int,V.tolist()[0])))
        V=V*A
    I=fl.nmod_mat(K,P).inv()
    def poly(M):return fl.nmod_poly((fl.nmod_mat([M.tolist()[0]],P)*I).tolist()[0],P)
    factors=f.factor()[1]
    print("separator",shift,sorted((h.degree(),e) for h,e in factors))
    return shift,f,[poly(A) for A in M]

import flint as fl
from math import comb
def setup(info,prime,k,A0,mode=None):
    global H,F,G,u,v,m,b,S,N,n,P,I,O,gg,ae
    P=prime;ae=A0
    m=3*k-1;b=m-3;N=m+b;n=3*ae+1;u=k+m*ae;v=u-n;S=u+v
    H=fl.nmod_poly(info[0],P)
    if mode is not None:
        H=mode
    I=fl.nmod_poly([1],P)
    O=fl.nmod_poly([],P)
    G=[I,I]+[fl.nmod_poly(a,P)%H for a in info[1:]]
    F=series(G,u,v,N-1)
    assert not any(F[m+1:])
    F=F[:m+1]
    gg=n*mul(F[-1],G[-1])
    assert unit(gg)
def series(F,num,den,t):
    E=[I]
    for j in range(1,t+1):
        E.append(sum((((num+den)*r-den*j)*mul(F[r],E[j-r]) for r in range(1,min(j,len(F)-1)+1)),O)*pow(j*den,-1,P))
    return E
def mul(x,y):return x*y%H
def unit(x):return x and x.gcd(H)==I
def inv(x):
    d,z,c=x.xgcd(H)
    assert d==I,d
    return z%H
def bounds(K,i):return list(range(3*K-(3*i)%n,0,-n))
def ker(i):
    L=S-i
    q,d=divmod(3*i,n)
    Q0=[O]*q+series(F,L,u,N-1-q)+([O] if d==0 else [])
    def recalc(T,K,Q):
        a=[]
        for t in range(N,N+len(T)-int(d>0)):
            total=sum(((K*(t-j-q)-L*j)*mul(x,Q[t-j]) for j,x in enumerate(T) if 0<=t-j<len(Q)),O)
            a.append(mul(total*n,inv(gg*L)))
        return a
    def get(Q):return (recalc(F,u,Q),recalc(G,v,Q))
    return [get(Q0)]+([get([O]*N+[I])] if d==0 else [])

# Scalar coefficient polynomials with base-64 exponent codes.
def add(x,y,s=1):
    if s%P==0:return x
    for j,c in y.items():
        z=x.get(j,O)+c*s
        if z:x[j]=z
        elif j in x:del x[j]
    return x
def scale(x,c):
    if isinstance(c,int):return add({},x,c)
    if not c:return {}
    return {j:w for j,v in x.items() if (w:=mul(v,c))}
def tm(x,y):
    h={}
    for j,c in x.items():
        for k,a in y.items():
            z=h.get(j+k,O)+mul(c,a)
            if z:h[j+k]=z
            elif j+k in h:del h[j+k]
    return h
def shift(x,j):return {j+k:h for k,h in x.items()}
def power(x,k):
    v={0:I}
    for j in range(k):v=tm(v,x)
    return v
def variable(j):return {64**j:I}
def wgt(j):
    return sum(w*((j//(64**i))%64) for i,w in enumerate(weights))
def jac(i,T,M=None):
    c=(3*i)%n
    J=[{} for _ in range(N+int(c==0))]
    for j in (range(i+1) if M else range(1,i)):
        if M and j not in (0,i):continue
        A=T[0][j];D=T[1][i-j]
        for h,x in A.items():
            for l,y in D.items():
                s=((u-j)*l-(v-i+j)*h)%P
                if s:
                    r,z=divmod(3*S-c-h-l,n)
                    assert not z and r>=0
                    add(J[r],tm(x,y),s)
    return J

def part(i,T):
    q,d=divmod(3*i,n)
    L=S-i
    J=[scale(v,-1) for v in jac(i,T)]
    Q=[]
    # W+uAJ at high weights
    for r in range(N+int(not d)):
        if r==N:
            Q.append({})
            break
        val={}
        for j in range(min(r,m)+1):
            jvec=scale(J[r-j],u)
            if j:add(jvec,Q[r-j],n*(u*(r-j-q)-L*j))
            add(val,scale(jvec,F[j]))
        if r==q:
            if val:raise ValueError(("incompatible",i,len(val)))
            Q.append({})
        else:Q.append(scale(val,-pow(n*u*(r-q),-1,P)))
    def one(f,K):
        row={}
        den=inv(gg*L)
        for t,h in enumerate(bounds(K,i),N):
            z={}
            for j in range(t-len(Q)+1,len(f)):
                tmp=scale(Q[t-j],n*(K*(t-j-q)-L*j))
                add(tmp,J[t-j],K)
                add(z,scale(tmp,f[j]))
            row[h]=scale(z,den)
        return row
    return (one(F,u),one(G,v)),J

def chart(i,Ftop,par,K):
    q,d=divmod(3*i,n)
    # row 0..q-1 has t^(j-q)
    chart0=[{} for _ in range(q)]
    for j in range(i+1):
        for h,x in Ftop[j].items():
            if not x:continue
            ell=(u*h+j-K)//n
            k=(m+1)//3
            for w in range(min(h,(i-j)//(n-ae))+1):
                zpow=k*h-ell-w
                assert zpow>=0
                bw=power(par.get("b",{}),w)
                if not bw:continue
                rem=i-j-w*(n-ae)
                for t in range(rem//n+1):
                    for e in range((rem-n*t)//(2*ae+1)+1):
                        r,z=divmod(rem-n*t-(2*ae+1)*e,ae+1)
                        if z or t+e+r>zpow:continue
                        R=zpow-t-e-r
                        j0=3*R+e+2*r-h+w+q
                        assert K-i==R+ae*(j0-q) and j0>=0
                        if j0>=q:continue
                        num=comb(h,w)*comb(zpow,t)*comb(zpow-t,e)*comb(zpow-t-e,r)*(-1)**e
                        u0=tm(x,bw)
                        for parname,count in (("B",r),("C",t),("d",e)):
                            if count:u0=tm(u0,power(par.get(parname,{}),count))
                        add(chart0[j0],u0,num)
    return chart0

def linearized(T,par,i,names):
    eq=chart(i,T[0],par,u)
    if i==n:eq.append(T[0][i].get(3*v,{}))
    return eq
def build(i,T,par,colnames):
    prev=[[row[0]]+[{} for _ in range(i-1)] for row in T]
    columns=[]
    base=ker(i)
    for name in colnames:
        h0=base[name] if isinstance(name,int) else [[],[]]
        B=[p+[{h:{0:x} for h,x in zip(bounds(K,i),f)}] for p,K,f in zip(prev,[u,v],h0)]
        D={name:{0:I}} if isinstance(name,str) else {}
        vec=linearized(B,D,i,colnames)
        columns.append([x.get(0,O) for x in vec])
    return list(map(list,zip(*columns)))
def elimin(M,rhs):
    # solve first len(unknown) suitable independent rows.
    m=len(M)
    if m==0:return [],[],[],I
    b=[{j:v for j,v in x.items()} for x in rhs]
    n=len(M[0])
    Z=[r[:] for r in M]
    ix=list(range(m))
    det=I
    for j in range(n):
        for k in range(j,m):
            if unit(Z[k][j]):break
        else:raise ValueError(("pivot",j,[v[j].gcd(H).degree() for v in Z[j:]]))
        if j!=k:
            Z[k],Z[j]=Z[j],Z[k];b[k],b[j]=b[j],b[k]
            ix[k],ix[j]=ix[j],ix[k]
        c=Z[j][j];det=mul(det,c);w=inv(c)
        Z[j]=[mul(w,x) for x in Z[j]]
        b[j]=scale(b[j],w)
        for k in range(m):
            if j!=k and Z[k][j]:
                w=Z[k][j]
                Z[k]=[x-mul(y,w) for x,y in zip(Z[k],Z[j])]
                add(b[k],scale(b[j],w),-1)
    return b[:n],ix[:n],ix[n:],det

def calculate(end=None,see=True):
    global weights,T,par,results,dets
    weights=list(range(1,ae+1))+[ae+1,2*ae+1]
    T=[[{h:{0:a} for h,a in zip(bounds(K,0),row)}] for K,row in zip([u,v],[F,G])]
    par={}
    results=[]
    dets=[]
    for i in range(1,(end or v-1)+1):
        q,d=divmod(3*i,n)
        A,J=part(i,T)
        base=ker(i)
        if i==ae+1:par["B"]=variable(ae)
        if i==2*ae+1:par["b"]=variable(ae+1)
        for l in range(2):T[l].append(A[l])
        if i<=ae:
            names=[];vals={0:variable(i-1)}
        else:
            names=list(range(len(base)))
            if i==2*ae+1:names.append("d")
            if i==n:names.append("C")
            M=build(i,T,par,names)
            # At i=n the gauge row must be retained.
            order=([len(M)-1]+list(range(len(M)-1))) if i==n else list(range(len(M)))
            eq=linearized(T,par,i,names)
            ans,X,Y,det=elimin([M[j] for j in order],[scale(eq[j],-1) for j in order])
            vals=dict(zip(names,ans))
            X=[order[j] for j in X];Y=sorted(order[j] for j in Y)
            dets.append(det)
            if see:print("layer",i,"fixed",X,"kept",Y,"det0",int(det[0]))
        for name,c in vals.items():
            assert all(wgt(j)==i for j in c)
            if isinstance(name,int):
                for K,arr,row in zip([u,v],base[name],A):
                    for h,z in zip(bounds(K,i),arr):add(row[h],scale(c,z))
            else:par[name]=c
        assert not any(add(y,x,-1) for x,y in zip(J,jac(i,T,True)))
        assert all(wgt(j)==i for row in A for vals in row.values() for j in vals)
        if i<=ae:continue
        eq=linearized(T,par,i,names)
        assert all(not eq[j] for j in X)
        for k0 in Y:
            assert all(wgt(j)==i for j in eq[k0])
            results.append((i,k0,eq[k0]))
    if see:
        print("residuals",[(d,k,len(f)) for d,k,f in results])
        print("par",[(k,len(f)) for k,f in par.items()])
    return results

from functools import lru_cache
def mons(d,j=None):
    if j is None:j=len(weights)
    if d<0:return []
    if not j:return [0] if d==0 else []
    return mons(d,j-1)+[x+64**(j-1) for x in mons(d-weights[j-1],j)]
def wmatrix(d,results,indices=None):
    M=mons(d)
    rows=[(i,t) for i,(degree,k,poly) in enumerate(results) for t in mons(d-degree)] if indices is None else indices
    return [[results[i][2].get(j-t,O) if j>=t else O for j in M] for i,t in rows],M,rows
def reducew(Z,verbose=False):
    Z=[row[:] for row in Z]
    if not Z:return [],[],O
    m=len(Z);n=len(Z[0]);ix=list(range(m))
    j=0;used=[];det=I
    for c in range(n):
        for t in range(j,m):
            if unit(Z[t][c]):break
        else:
            if verbose:print('no unit',c,[Z[t][c].gcd(H).degree() for t in range(j,min(j+15,m))])
            continue
        used.append(c)
        if t!=j:
            Z[j],Z[t]=Z[t],Z[j]
            ix[t],ix[j]=ix[j],ix[t]
        w=Z[j][c];det=mul(det,w)
        wi=inv(w)
        Z[j]=[mul(wi,x) for x in Z[j]]
        for a in range(j+1,m):
            w=Z[a][c]
            if w:
                Z[a]=[x-mul(w,y) for x,y in zip(Z[a],Z[j])]
        j+=1
        if j==m:break
    return ix[:j],used,det
def rankat(results,d,verbose=False):
    Z,M,rows=wmatrix(d,results)
    ix,used,det=reducew(Z,verbose)
    print("rank",d,len(rows),len(M),len(used),set(range(len(M)))-set(used))
    return [rows[j] for j in ix],det

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    shift0,modulus,U=sep()
    assert shift0==0
    info=[list(map(int,v.coeffs())) for v in [modulus,*U]]
    setup(info,31,3,2)
    R=calculate()
    stored=(Path(__file__).with_name("orbit.log")).read_text(encoding="utf8")
    assert list(map(int,stored.split("g2 polynomial low to high ")[1].splitlines()[0].split()))==info[0]
    for j in range(9,12):rows,minor=rankat(R,j)
    assert unit(minor) and len(rows)==24
    MM,WW,L=wmatrix(11,R)
    assert sorted(rows)==sorted(L[:24])
    print("selected row numbers after exchanges",*[L.index(t)+1 for t in rows])
    print("monomial codes",*WW)
    print("minor after exchanges",*map(int,minor.coeffs()))
    assert unit(R[0][2][64*3]) and unit(R[0][2][4096*2])
    assert unit(R[7][2][262144*2])
    print("PASS - search agrees with the fixed choices")
