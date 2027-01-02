"""Verify fixed layer systems in F_29[T]/H, using the Python standard library.
The search routine and its pivot choices are not called by this check.
"""
from fiber113 import read, ordinary_edge, egcd, P, trim, divrem, conv
from struct import pack,unpack
from math import comb

s,table=read()
ht=table[0]
N=len(ht)-1
def enc(a):
    return int.from_bytes(pack("<%dI"%len(a),*a),"little")
def digs(x,n=N):
    return unpack("<%dI"%n,x.to_bytes(4*n,"little"))
def norm(z):
    return enc([c%P for c in digs(z)])

# Precompute the images of T^99,...,T^196 using ordinary long division.
reduce_power=[enc(divrem([0]*j+[1],ht)[1]) for j in range(N,2*N-1)]
def times(a,b):
    if not a or not b:return 0
    if a==1:return b
    if b==1:return a
    raw=a*b
    low=raw&((1<<(32*N))-1)
    high=digs(raw>>(32*N),N-1)
    return norm(low+sum((v%P)*r for v,r in zip(high,reduce_power)))
def invert(a):
    gcd,z=egcd(trim(digs(a)),ht)
    assert gcd==[1]
    y=enc(divrem(z,ht)[1])
    assert times(a,y)==1
    return y
def neg(a):return norm((P-1)*a)
def add(a,b):return norm(a+b)
def sub(a,b):return norm(a+(P-1)*b)
def scalar(a,t):return norm(a*(t%P))

def cross_check():
    assert (2*N-1)*(P-1)**2<2**32
    f,g=ordinary_edge(table)
    a=list(map(enc,f+g))
    for x in a:
        for y in a:
            ordinary=divrem(conv(trim(digs(x)),trim(digs(y))),ht)[1]
            assert times(x,y)==enc(ordinary)
    print("packed products checked against long division",len(a)**2)
    return list(map(enc,f)),list(map(enc,g))

# Weighted polynomials in three remaining parameters, exponent tuples.
one=(0,0,0)
X=(1,0,0)
Y=(0,1,0)
Z=(0,0,1)
def number(a):return {one:a} if a else {}
def acc(q,p,t=1):
    if t%P:
        for m,c in p.items():
            v=norm(q.get(m,0)+c*(t%P))
            if v:q[m]=v
            elif m in q:del q[m]
    return q

def cp(q,c):
    return {m:v for m,a in q.items() if (v:=times(a,c))}
def mul(A,B):
    h={}
    for (i,j,k),x in A.items():
        for (u,v,w),y in B.items():
            m=(i+u,j+v,k+w)
            h[m]=h.get(m,0)+times(x,y)
    return {m:z for m,r in h.items() if (z:=norm(r))}
def power(q,j):
    s=number(1)
    for i in range(j):s=mul(s,q)
    return s
def wt(a):return a[0]+2*a[1]+3*a[2]
def check(q,d):
    assert all(wt(m)==d and 0<z<1<<(32*N) for m,z in q.items())
def unpacked(q):
    return [(m,list(digs(z))) for m,z in sorted(q.items())]

def linear(A,rhs):
    # Square system with a column of weighted polynomials. Invert only units.
    n=len(A)
    assert len(rhs)==n and all(len(row)==n for row in A)
    Z=[list(row) for row in A]
    V=[row.copy() for row in rhs]
    det=1
    for i in range(n):
        for j in range(i,n):
            if Z[j][i] and egcd(trim(digs(Z[j][i])),ht)[0]==[1]:break
        else:raise ValueError(("no pivot unit",i))
        if j!=i:
            Z[i],Z[j]=Z[j],Z[i]
            V[i],V[j]=V[j],V[i]
            det=neg(det)
        a=Z[i][i]
        det=times(det,a)
        inv=invert(a)
        Z[i]=[times(inv,z) for z in Z[i]]
        V[i]=cp(V[i],inv)
        for j in range(n):
            if i==j or not Z[j][i]:continue
            c=Z[j][i]
            Z[j]=[sub(z,times(c,b)) for z,b in zip(Z[j],Z[i])]
            acc(V[j],cp(V[i],c),-1)
    for i in range(n):
        assert Z[i]==[int(i==j) for j in range(n)]
        residual={}
        for j in range(n):acc(residual,cp(V[j],A[i][j]))
        assert residual==rhs[i]
    assert times(invert(det),det)==1
    return V,det

# X is the parameter of weight 1, Y of weight 2, Z of weight 3.
# (11,h), (7,h) are positions at p^h in the two current layers.
extra={2:["B"],3:["b","d"],4:["C"]}
fixed={1:(18,X),2:(19,Y),3:(20,Z)}
omitted={1:50,2:47,3:48,4:41,5:46,6:51}
constraint={1:[],2:[31],3:[28,32],4:[29,33],5:[22],6:[19]}
leftover={1:[],2:[],3:[],4:[25],5:[26,30],6:[23,27,31]}

def support(K,i):
    return [h for h in range(1,3*K+1) if (11*h+i-K)%4==0]
def jac(T,i):
    result={}
    for j in range(i+1):
        for a,U in T[11][j].items():
            for b,V in T[7][i-j].items():
                c=(11-j)*b-(7-i+j)*a
                if c and a+b-1!=omitted[i]:
                    acc(result.setdefault(a+b-1,{}),mul(U,V),c)
    return result

def polynomial_test(F,base,par,i):
    # Coefficient at w^(11-i) on substituting p=h+b/w^3.
    # The term -ell/w^11 first enters beyond this computation.
    out={}
    for j in range(i+1):
        if (i-j)%3:continue
        z=(i-j)//3
        bpower=power(par["b"],z)
        for m,f in F[j].items():
            if m>=z:
                acc(out.setdefault(m-z,{}),mul(f,bpower),comb(m,z))
    # Subtract earlier P,t columns expanded by the multinomial theorem.
    for j in range(i):
        for m,f in base[j].items():
            assert (11-j+m)%4==0
            n=(11-j+m)//4
            for a in range((i-j)//2+1):
                for b in range((i-j-2*a)//3+1):
                    rem=i-j-2*a-3*b
                    if rem%4:continue
                    c=rem//4
                    h=m-2*a-b
                    if h<0 or a+b+c>n:continue
                    coef=-(-1)**(a+c)*comb(n,a)*comb(n-a,b)*comb(n-a-b,c)
                    prod=f
                    for name,d in (("B",a),("d",b),("C",c)):
                        if d:prod=mul(prod,power(par[name],d))
                    acc(out.setdefault(h,{}),prod,coef)
    return out

def compute(T,base,A,i,jrows,vals):
    layers={K:T[K]+[{h:vals.get((K,h),{}) for h in support(K,i)}] for K in (11,7)}
    par={name:A.get(name,vals.get(name,{})) for name in ("b","B","d","C")}
    J=jac(layers,i)
    E=polynomial_test(layers[11],base,par,i)
    R=[J.get(h,{}) for h in jrows]+[E.get(h,{}) for h in constraint[i]]
    if i==4:R.append(vals.get((11,21),{}))
    return layers,E,R

def work(F,G):
    T={11:[{33-4*j:number(x) for j,x in enumerate(F)}],
       7:[{21-4*j:number(x) for j,x in enumerate(G)}]}
    base=[T[11][0]]
    par={}
    residual={}
    determinants=[]
    for i in range(1,7):
        jrows=[j for j in range(1,54) if (j-1-i)%4==0 and j!=omitted[i]]
        names=extra.get(i,[])+[(K,h) for K in (11,7) for h in support(K,i)]
        vals={}
        if i in fixed:
            h,var=fixed[i]
            vals[7,h]={var:1}
            names.remove((7,h))
        init=compute(T,base,par,i,jrows,vals)[2]
        for q in init:check(q,i)
        # Extract linear terms using zero lower variables, keeping the leading forms.
        cols=[]
        T0={K:V[:1]+[{}]*(i-1) for K,V in T.items()}
        B0=base[:1]+[{}]*(i-1)
        for name in names:
            q=compute(T0,B0,{},i,jrows,{name:number(1)})[2]
            assert all(set(u)<={one} for u in q)
            cols.append([u.get(one,0) for u in q])
        M=[list(row) for row in zip(*cols)]
        values,det=linear(M,[acc({},z,-1) for z in init])
        determinants.append(det)
        vals.update(dict(zip(names,values)))
        T,diff,L=compute(T,base,par,i,jrows,vals)
        assert not any(L)
        for y in extra.get(i,[]):par[y]=vals[y]
        for r in vals.values():check(r,i)
        bound=3*(11-i)
        assert all(not v or (h-bound)%4==0 for h,v in diff.items())
        base.append({h:v for h,v in diff.items() if h<=bound and v})
        for h in leftover[i]:
            check(diff[h],i)
            residual[i,h]=diff[h]
        print("system",i,"size",len(names),"determinant at T=0",digs(det)[0])
    assert set(par)=={"B","b","d","C"}
    check(par["C"],4)
    print("artificial C at T=0",[(m,digs(a)[0]) for m,a in sorted(par["C"].items())])
    basis=[(6,0,0),(4,1,0),(2,2,0),(0,3,0),(3,0,1),(1,1,1),(0,0,2)]
    p=residual[4,25]
    rows=[mul(p,{(2,0,0):1}),mul(p,{Y:1})]+[
        mul(residual[5,i],{X:1}) for i in (26,30)]+[
        residual[6,i] for i in (23,27,31)]
    for row in rows:
        check(row,6)
        assert set(row)<=set(basis)
    M=[[q.get(m,0) for m in basis] for q in rows]
    _,det=linear(M,[{} for _ in basis])
    determinants.append(det)
    print("weight six at T=0")
    for row in M:print(*[digs(c)[0] for c in row])
    print("determinant at T=0",digs(det)[0])
    print("determinant coefficient vectors")
    for a in determinants:
        print("".join("0123456789abcdefghijklmnopqrs"[n] for n in digs(a)))
    return determinants,T,par,residual

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    work(*cross_check())
    print("PASS - seven fixed matrices are invertible at every point of H")
