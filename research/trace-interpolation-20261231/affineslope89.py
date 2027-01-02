"""Find polynomial rows, check all required projections and exclude the last slope."""
from flint import fmpq as q
from functools import lru_cache
from flint import fmpq_mpoly_ctx as ctx
R=ctx.get(('z','u','v'))
S=ctx.get(('u','v'))
z,u,v=R.gens()
U,V=S.gens()
def coeffs(p):
    pol={}
    for (i,j,k),c in p.to_dict().items():
        pol.setdefault(int(i),{})[(int(j),int(k))]=c
    return {e:S.from_dict(d) for e,d in pol.items()}
def syz(m,d,K,depth=3,cert=None):
    c1,c0=R.gens()[1:]
    if cert is not None:c1=R.constant(q(18225,28))
    # T=c1*C+c0
    t=c0+c1*z
    one=R.constant(1)
    if m==4:
        P=[q(3,64),0,1]
        Q=[0,0,q(9,8),0,1]
    else:
        P=[-111375,12825,-450,5]
        Q=[q(422364375,2),-22416750,850500,-12150,0,1]
    n=3*(m-1)
    def mul(a,p):
        return [x*p for x in a]
    def add(*a):return [sum(e) for e in zip(*a)]
    @lru_cache(None)
    def val(i,j):
        if j>=3:
            return add(mul(val(i,j-3),t),*(mul(val(i+l,j-2),3*a) for l,a in enumerate(P) if a),*(mul(val(i+l,j-3),a) for l,a in enumerate(Q) if a))
        if i>=m-1:
            k=i-m+1
            return mul(add(mul(jval(k,j),z),*(mul(val(k+l-1,j+1),-3*l*P[l]) for l in range(1,m-1)),
                       *(mul(val(k+l-1,j),-l*Q[l]) for l in range(1,m))),q(1,m))
        return [one*int(g==i+(m-1)*j) for g in range(n)]
    @lru_cache(None)
    def jval(i,j):
        return add(mul(val(i,j+2),3),*(mul(val(i+l,j),-3*a) for l,a in enumerate(P)))
    def by(v,i,j):
        return add(*(mul(val(idx%(m-1)+i,idx//(m-1)+j),e) for idx,e in enumerate(v) if e))
    def W(v):return add(by(v,0,1),mul(by(v,1,0),-z))
    def L(v):return add(mul(by(v,0,2),3),*(mul(by(v,l,0),-3*a) for l,a in enumerate(P)))
    def E(v):return add(L(by(v,1,0)),mul(v,-c1))
    u=val(0,0)
    J=L(u)
    base=[L(J),W(L(J)),E(J)]
    rem=[E(E(u)),mul(W(E(J)),2),W(W(L(J)))]
    zero=S.constant(0)
    def cols(a):
        return [coeffs(f) for f in a]
    def co(v,e):
        return [p.get(e-h,zero) for h in range(K+1) for p in v]
    def kill(v,b):
        return [co(v,e) for e in range(max(0,b+1),K+1+max(max(p,default=-1) for p in v))]
    cond=sum([kill(cols(v),-1) for v in base],[])
    targ=add(*(mul(co(cols(f),d-m+j),d**j) for j,f in enumerate(rem)))
    coeff=[]
    if cert is not None:
        def dot(f):
            return sum(h*e for h,e in zip(cert,f))
        assert not any(dot(f) for f in base)
        for a0 in range(depth):
            coeff.append([dot(f) for f in rem])
            rem=list(map(W,rem))
        return coeff
    for a0 in range(0,depth):
        for j,f in enumerate(rem):
            cond+=kill(cols(f),d-m+j+d*a0-int(d!=3 and a0>0))
        coeff.append(add(*(mul(co(cols(f),d-m+j+d*a0),d**j) for j,f in enumerate(rem))))
        if d==3 and a0==1:
            targ=add(*(mul(co(cols(f),d-m+j+d*a0),d**j) for j,f in enumerate(rem)))
        if (6+a0)*m+(K-2)*(m-3)<(d-m+d*a0)*(m-3):break
        rem=list(map(W,rem))
    if depth>3: assert (6+a0)*m+(K-2)*(m-3)<(d-m+d*a0)*(m-3)
    return cond,targ,coeff

def ff(M,w):
    # Eliminate over the polynomial ring, normalizing each pivot row.
    rows=[a[:] + [S.constant(int(i==len(M)))] for i,a in enumerate(M+[w])]
    ps=[]
    for j in range(len(w)):
        best=None
        for i,row in enumerate(rows):
            for k,p in enumerate(row[:-1]):
                if not p:continue
                kt=(p.total_degree(),len(p),i,k)
                if best is None or kt<best:best=kt
        if best is None:break
        _,_,i,k=best
        l=rows.pop(i)
        lc=l[k].leading_coefficient()
        l=[e/lc for e in l]
        p=l[k]
        ps.append((k,l))
        rr=[]
        for row in rows:
            a=row[k]
            if a:
                row=[e*p-a*h if e or h else e for e,h in zip(row,l)]
                g=None
                for h in row:
                    if h:
                        g=h if g is None else g.gcd(h)
                        if g.is_constant():break
                if g and not g.is_constant():
                    row=[h/g for h in row]
            if any(row):rr.append(row)
        rows=rr

    assert not rows
    return ps,rows

def vector(M,w,ps):
    x=[S.constant(0)]*len(w)+[S.constant(1)]
    for j,row in reversed(ps):
        n=row[-1]*x[-1]-sum(h*g for h,g in zip(row[:-1],x) if h and g)
        if n:
            a=n.gcd(row[j])
            x=[g*(row[j]/a) for g in x]
            x[j]=n/a
    assert not any(sum(g*h for g,h in zip(x,row) if g and h) for row in M)
    assert sum(g*h for g,h in zip(w,x))==x[-1]
    return [g/x[-1].leading_coefficient() for g in x]

def find(m,d,K):
    M,w,cf=syz(m,d,K)
    ps,_=ff(M,w)
    x=vector(M,w,ps)
    # Do not rely on symbolic pivots after specializing parameters.
    full,target,coeff=syz(m,d,K,40)
    assert not any(sum(a*b for a,b in zip(x,row) if a and b) for row in full)
    assert sum(a*b for a,b in zip(x,target))==x[-1]
    values=[sum(a*b for a,b in zip(x,r)) for r in coeff]
    assert x[-1]==(U if d!=3 else U**2-q(18225,28)*U)
    assert [(n,p) for n,p in enumerate(values) if p]==[(int(d==3),x[-1])]
    print("m d degree",m,d,K,"last n",len(coeff)-1,"zero conditions",len(full))
    print("row and desired coefficient",x)
    return x
def exrow(x):
    def sub(g):
        return sum(R.constant(c*q(18225,28)**int(i))*v**int(j) for (i,j),c in g.to_dict().items())
    return [sub(a)+z*sub(b) for a,b in zip(x[:12],x[12:24])]

def checklast(row,N=6):
    Z=ctx.get(("v","beta"))
    w,b=Z.gens()
    # terms needed through order N
    rr=syz(5,3,1,2*N+33,exrow(row))
    zero=Z.constant(0)
    one=Z.constant(1)
    assert not any(rr[0])
    terms=[]
    for n,row in enumerate(rr[1:],1):
        val=[]
        for j,p in enumerate(row):
            arr=[zero]*(N+1)
            for (i,r,l),coef in p.to_dict().items():
                a=3*n-2+j-int(i)
                assert not r and a>=0
                if a<=N:arr[a]+=coef*w**int(l)
            val.append(arr)
        if any(any(t) for t in val):terms.append((n,val))
    print("terms",[n for n,_ in terms])
    def add(u,v):return [r+s for r,s in zip(u,v)]
    def mul(u,v):
        return [sum(u[j]*v[i-j] for j in range(i+1)) for i in range(N+1)]
    def inv(u):
        r=[one]
        for j in range(1,N+1):r.append(-sum(u[i]*r[j-i] for i in range(1,j+1)))
        return r
    unit=[one]+[zero]*N
    def fn(U):
        invU=inv(U)
        rate=mul([(3-i)*e for i,e in enumerate(U)],invU)
        rate2=mul(rate,rate)
        out=[zero]*(N+1)
        for n,(r0,r1,r2) in terms:
            p=add(add(r0,mul(rate,r1)),mul(rate2,r2))
            for j in range(n-1): p=mul(p,invU)
            out=add(out,[e*b**(n-1) for e in p])
        return out
    V=unit[:]
    for j in range(1,4):
        first=fn(V)
        assert not any(first[:j])
        V[j]=one
        a=fn(V)[j]-first[j]
        assert a==q(-7240883625*j,43904)
        V[j]=-first[j]/a
        print("solved",j,"linear coeff",a,"terms",len(V[j]))
    ans=fn(V)
    assert not any(ans[:4])
    import sympy as sp
    v0,beta=sp.symbols("v beta")
    def expr(t):
        r=sum(sp.Rational(str(c))*v0**int(i)*beta**int(j) for (i,j),c in t.to_dict().items())
        return sp.Poly(r,v0,beta,domain=sp.QQ).clear_denoms()[1].primitive()[1].as_expr()
    polys=[expr(t) for t in ans[4:]]
    print("degrees",[sp.total_degree(p) for p in polys])
    r=[sp.Poly(sp.resultant(polys[0],p,v0),beta,domain=sp.QQ) for p in polys[1:]]
    print("resultants",[t.degree() for t in r],"gcd",r[0].gcd(r[1]).as_expr())
    assert [t.degree() for t in r]==[40,48] and r[0].gcd(r[1]).degree()==0
    return polys

if __name__=="__main__":
    find(4,5,2)
    find(5,4,1)
    checklast(find(5,3,1))
    print("All three affine-slope obstructions verified.")
