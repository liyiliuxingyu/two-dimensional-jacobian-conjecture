"""Separate computation by descending auxiliary-polynomial coefficients.
For the chart rows this program keeps every nonnegative pi power, even
when its index corresponds to a negative t power, and expands forward.
"""
from math import comb
from orbit114 import mul,plus,sub,inv,sc,total,orbits,edge
from columns114 import calculation,encoding

P=31
u,v,n,m,b,N,S,ae=19,12,7,8,5,13,31,2
O,I=0,1
def setup(S):
    global F,G,gg
    F,G=edge(S)
    gg=sc(mul(F[-1],G[-1]),7)
    assert gg

def series(F,num,den,t):
    E=[I]
    for j in range(1,t+1):
        E.append(sc(total(sc(mul(F[r],E[j-r]),(num+den)*r-den*j)
                          for r in range(1,min(j,len(F)-1)+1)),pow(j*den,-1,P)))
    return E

def bounds(K,i):return list(range(3*K-(3*i)%n,0,-n))
def ker(i):
    L=S-i
    q,d=divmod(3*i,n)
    Q0=[O]*q+series(F,L,u,N-1-q)+([O] if d==0 else [])
    def recalc(T,K,Q):
        a=[]
        for t in range(N,N+len(T)-int(d>0)):
            z=total(sc(mul(x,Q[t-j]),K*(t-j-q)-L*j)
                    for j,x in enumerate(T) if 0<=t-j<len(Q))
            a.append(mul(sc(z,n),inv(sc(gg,L))))
        return a
    def get(Q):return (recalc(F,u,Q),recalc(G,v,Q))
    return [get(Q0)]+([get([O]*N+[I])] if d==0 else [])

# Scalar coefficient polynomials with base-64 exponent codes.
def add(x,y,s=1):
    if s%P==0:return x
    for j,c in y.items():
        z=plus(x.get(j,O),sc(c,s))
        if z:x[j]=z
        elif j in x:del x[j]
    return x
def scale(x,c):
    if not c:return {}
    return {j:w for j,v in x.items() if (w:=mul(v,c))}
def tm(x,y):
    h={}
    for j,c in x.items():
        for k,a in y.items():
            z=plus(h.get(j+k,O),mul(c,a))
            if z:h[j+k]=z
            elif j+k in h:del h[j+k]
    return h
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
    J=[scale(v,30) for v in jac(i,T)]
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
        else:Q.append(scale(val,(-pow(n*u*(r-q),-1,P))%P))
    def one(f,K):
        row={}
        den=inv(sc(gg,L))
        for t,h in enumerate(bounds(K,i),N):
            z={}
            for j in range(t-len(Q)+1,len(f)):
                tmp=scale(Q[t-j],n*(K*(t-j-q)-L*j)%P)
                add(tmp,J[t-j],K)
                add(z,scale(tmp,f[j]))
            row[h]=scale(z,den)
        return row
    return (one(F,u),one(G,v)),J


def forward(i,Ftop,par,old):
    out={}
    for w in range(i//5+1):
        v=power(par.get("b",{}),w)
        for h,q in Ftop[i-5*w].items():
            if h>=w:add(out.setdefault(h-w,{}),tm(v,q),comb(h,w))
    for j in range(i):
        for h,q in old[j].items():
            R,r=divmod(u-j+2*h,n)
            assert not r and R>=0
            for c in range((i-j)//7+1):
                for e in range((i-j-7*c)//5+1):
                    a,r=divmod(i-j-7*c-5*e,3)
                    y=h-2*a-e
                    if r or a+e+c>R or y<0:continue
                    v=q
                    for name,d in [("C",c),("d",e),("B",a)]:
                        if d:v=tm(v,power(par.get(name,{}),d))
                    coef=-(-1)**(a+c)*comb(R,a)*comb(R-a,e)*comb(R-a-e,c)
                    add(out.setdefault(y,{}),v,coef)
    out={h:v for h,v in out.items() if v}
    assert all((u-i+2*h)%7==0 and h<=3*u for h in out)
    return out

def linearized(T,par,i,old):
    raw=forward(i,T[0],par,old)
    rows=[raw.get(h,{}) for h in bounds(u,i) if h>3*(u-i)]
    if i==n:rows.append(T[0][i].get(3*v,{}))
    return rows,raw
def build(i,T,par,colnames):
    prev=[[row[0]]+[{} for _ in range(i-1)] for row in T]
    columns=[]
    base=ker(i)
    for name in colnames:
        h0=base[name] if isinstance(name,int) else [[],[]]
        B=[p+[{h:{0:x} for h,x in zip(bounds(K,i),f)}] for p,K,f in zip(prev,[u,v],h0)]
        D={name:{0:I}} if isinstance(name,str) else {}
        vec=linearized(B,D,i,prev[0])[0]
        columns.append([x.get(0,O) for x in vec])
    return list(map(list,zip(*columns)))

def solve(M,rhs):
    k=len(M)
    v=[x.copy() for x in rhs]
    assert k==len(v) and all(len(r)==k for r in M)
    A=[x[:] for x in M]
    det=1
    for j in range(k):
        t=next(t for t in range(j,k) if A[t][j])
        if t!=j:
            A[t],A[j]=A[j],A[t];v[t],v[j]=v[j],v[t]
            det=sc(det,-1)
        c=A[j][j];a=inv(c);det=mul(det,c)
        A[j]=[mul(a,x) for x in A[j]]
        v[j]=scale(v[j],a)
        for h in range(j+1,k):
            y=A[h][j]
            if y:
                A[h]=[sub(c,mul(z,y)) for c,z in zip(A[h],A[j])]
                add(v[h],scale(v[j],y),-1)
    for j in reversed(range(k)):
        for t in range(j):add(v[t],scale(v[j],A[t][j]),-1)
    for r,f in zip(M,rhs):
        y={}
        for c,z in zip(r,v):add(y,scale(z,c))
        assert y==f
    return v,det

def calculate():
    global weights
    weights=[1,2,3,5]
    T=[[{h:({0:a} if a else {}) for h,a in zip(bounds(K,0),row)}] for K,row in zip([u,v],[F,G])]
    old=[T[0][0]]
    par={}; results=[]; dets=[]
    for i in range(1,12):
        A,J=part(i,T)
        base=ker(i)
        if i==3:par["B"]=variable(2)
        if i==5:par["b"]=variable(3)
        for l in range(2):T[l].append(A[l])
        if i<=2:
            vals={0:variable(i-1)}
        else:
            names=list(range(len(base)))
            if i==5:names.append("d")
            if i==7:names.append("C")
            M=build(i,T,par,names)
            eq=linearized(T,par,i,old)[0]
            X=[3,0,1] if i==7 else ([0,1] if i==5 else [0])
            Y=[k for k in range(len(eq)) if k not in X]
            ans,det=solve([M[j] for j in X],[scale(eq[j],30) for j in X])
            assert det
            dets.append(det)
            vals=dict(zip(names,ans))
        for name,c in vals.items():
            assert all(wgt(j)==i for j in c)
            if isinstance(name,int):
                for K,arr,row in zip([u,v],base[name],A):
                    for h,z in zip(bounds(K,i),arr):add(row[h],scale(c,z))
            else:par[name]=c
        assert not any(add(y,x,-1) for x,y in zip(J,jac(i,T,True)))
        assert all(wgt(j)==i for row in A for vals in row.values() for j in vals)
        eq,raw=linearized(T,par,i,old)
        old.append(raw)
        if i<=2:continue
        assert all(not eq[j] for j in X)
        for k0 in Y:
            assert all(wgt(j)==i for j in eq[k0])
            results.append((i,eq[k0]))
    return T,par,results,dets

def recode(f):
    return {sum(j*64**i for i,j in enumerate(k)):x for k,x in f.items()}
def compare(a):
    setup(a)
    T,par,R,ds=calculate()
    det,single,d,r,mat=calculation(a)
    checks=0
    for K,tab in zip([19,12],T):
        for i,layer in enumerate(tab):
            for h,y in layer.items():
                assert y==recode(d[K,i,h]),(K,i,h)
                checks+=1
    for k,f in par.items():
        assert recode(d[k])==f
        checks+=1
    assert R==[(i,recode(f)) for i,f in r]
    assert len(ds)==9 and all(ds)
    return checks,len(R),ds

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    checks=0
    print("orbit / compressed determinants at levels 3 to 11")
    for L in orbits():
        k,r,z=compare(L[0])
        print("-".join(map(str,L[0])),*(encoding(x) for x in z))
        checks+=k+r
    print("layer entries, parameters and residual polynomials matched",checks)
    print("PASS - direct matrices agree with the descending recurrence and forward chart")
