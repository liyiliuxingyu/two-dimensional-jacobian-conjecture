"""Full coefficient matrices for (19,12). No compressed integration is used.
The four free symbols are x,y,B,b, of weights 1,2,3,5. Rows of the
Jacobian use X,s. Rows at negative t use a direct trinomial substitution.
"""
from math import comb
from functools import lru_cache
from orbit114 import p,orbits,edge,mul,sub,plus,negative,total,inv,sc,power,digits

wt=(1,2,3,5)
unit=(0,0,0,0)
def const(x):return {unit:x} if x else {}
def symbol(j):return {tuple(int(i==j) for i in range(4)):1}
def weight(k):return sum(i*j for i,j in zip(k,wt))
def combine(f,g,c=1):
    if c:
        for k,x in g.items():
            y=plus(f.get(k,0),mul(x,c)) if c!=1 else plus(f.get(k,0),x)
            if y:f[k]=y
            elif k in f:del f[k]
    return f
def product(f,g):
    out={}
    for (i,j,k,l),a in f.items():
        for (r,s,t,u),b in g.items():
            q=i+r,j+s,k+t,l+u
            x=plus(out.get(q,0),mul(a,b))
            if x:out[q]=x
            elif q in out:del out[q]
    return out
def determinant(A,rhs):
    n=len(A)
    assert n==len(rhs) and all(len(x)==n for x in A)
    M=[row[:] for row in A]
    v=[f.copy() for f in rhs]
    d=1
    for j in range(n):
        pivot=next(k for k in range(j,n) if M[k][j])
        if j!=pivot:
            d=negative(d)
            M[j],M[pivot]=M[pivot],M[j]
            v[j],v[pivot]=v[pivot],v[j]
        h=M[j][j]
        d=mul(d,h)
        a=inv(h)
        M[j]=[mul(t,a) for t in M[j]]
        v[j]=combine({},v[j],a)
        for k in range(n):
            if k!=j and M[k][j]:
                y=M[k][j]
                M[k]=[sub(t,mul(y,z)) for t,z in zip(M[k],M[j])]
                combine(v[k],v[j],negative(y))
    assert M==[[int(i==j) for j in range(n)] for i in range(n)]
    for row,f in zip(A,rhs):
        s={}
        for c,q in zip(row,v):combine(s,q,c)
        assert s==f
    return v,d

def places(K,i):
    return [(K,i,h) for h in range(3*K,0,-1) if (19*h+i-K)%7==0]
def degree(key):
    K,i,h=key
    j,r=divmod(19*h+i-K,7)
    assert not r and j>=0
    return j

# A term in an equation is a coefficient in F_31 and a tuple of input keys.
@lru_cache(None)
def jacobian(i):
    rows={s:[] for s in range(1,93) if (s-1+3*i)%7==0}
    for j in range(i+1):
        for x in places(19,j):
            for y in places(12,i-j):
                h=x[-1];k=y[-1]
                c=7*(h*degree(y)-k*degree(x))
                assert c==(19-j)*k-(12-i+j)*h
                if c%31:rows[h+k-1].append((c%31,(x,y)))
    return rows
@lru_cache(None)
def chart(K,i):
    q=3*i//7
    rows=[[] for _ in range(q)]
    for j in range(i+1):
        for key in places(K,j):
            h=key[2]
            for r in range(min(h,(i-j)//5)+1):
                m=3*h-degree(key)-r
                assert m>=0
                for b in range(q):
                    # P has weight one, t has weight two. Extract t^(b-q).
                    e=K-i+2*(q-b)
                    if e>m:continue
                    for c in range(m-e+1):
                        for a in range(m-e-c+1):
                            s=m-e-c-a
                            if 3*e+2*a+s-h+r!=b-q:continue
                            assert i==j+5*r+7*c+3*a+5*s
                            z=comb(h,r)*comb(m,e)*comb(m-e,c)*comb(m-e-c,a)*(-1)**s
                            tup=(key,)+("b",)*r+("B",)*a+("d",)*s+("C",)*c
                            rows[b].append((z%31,tup))
    return rows
def equation(L,d):
    s={}
    for c,keys in L:
        if c:
            x=d.get(keys[0],{})
            for k in keys[1:]:
                if not x:break
                x=product(x,d.get(k,{}))
            combine(s,x,c)
    return s

def linearize(L,d,unknown):
    # Extract the current columns using the keys of the monomials.
    # No positive-weight old variable may occur beside a new one.
    row=[0]*len(unknown)
    for c,keys in L:
        pos=[k for k in keys if k in unknown]
        if pos:
            assert len(pos)==1
            a=pos[0]
            for k in keys:
                if k!=a:
                    assert isinstance(k,tuple) and k[1]==0
                    c=mul(c,d[k].get(unit,0))
            j=unknown.index(a)
            row[j]=plus(row[j],c)
    return row

def layer(i,d):
    jo=3*(31-i)-1
    jac=jacobian(i)
    assert jo in jac
    rows=[jac[k] for k in sorted(jac) if k!=jo]
    eq=chart(19,i)
    n=2 if i in (5,7) else min(1,len(eq))
    rows.extend(eq[:n])
    unk=places(19,i)+places(12,i)
    if i==5:unk.append("d")
    if i==7:
        unk.append("C")
        rows.append([(1,((19,7,36),))])
    if i in (1,2):
        # Free coefficient of Q=19*A*V-12*D*U at its largest possible degree.
        rows.append([(19,(places(12,i)[0],)),((-12)%31,(places(19,i)[0],)),
                     (30,("xy"[i-1],))])
    assert all(k not in d for k in unk) and len(rows)==len(unk)
    M=[linearize(L,d,unk) for L in rows]
    rhs=[combine({},equation(L,d),30) for L in rows]
    sol,det=determinant(M,rhs)
    assert det and all(weight(k)==i for f in sol for k in f)
    d.update(zip(unk,sol))
    assert not any(equation(L,d) for L in rows)
    # Check the row dropped in forming the square matrix.
    assert not equation(jac[jo],d)
    return det,[equation(L,d) for L in eq[n:]]

@lru_cache(None)
def monomials(d,j=4):
    if d<0:return ()
    if not j:return (unit,) if d==0 else ()
    v=monomials(d,j-1)
    return v+tuple(t[:j-1]+(t[j-1]+1,)+t[j:] for t in monomials(d-wt[j-1],j))
def initial(S):
    f,g=edge(S)
    d=dict(zip(places(19,0),map(const,f)))
    d.update(zip(places(12,0),map(const,g)))
    d.update({name:symbol(j) for j,name in enumerate(("x","y","B","b"))})
    return d
def encoding(x):
    return "".join("0123456789abcdefghijklmnopqrstu"[i] for i in digits(x))
def calculation(S):
    d=initial(S)
    dets=[]
    rows=[]
    residuals=[]
    basis=monomials(11)
    assert len(basis)==24 and len(set(basis))==24
    for i in range(1,12):
        v,r=layer(i,d)
        dets.append(v)
        for poly in r:
            residuals.append((i,poly))
            assert all(weight(k)==i for k in poly)
            for t in monomials(11-i):
                a=product({t:1},poly)
                assert set(a)<=set(basis)
                rows.append([a.get(k,0) for k in basis])
    assert [i for i,f in residuals]==[6,7,8,8,9,9,10,10,10,11,11,11]
    assert len(rows)==26
    dets.append(determinant(rows[:24],[{} for t in basis])[1])
    assert all(dets)
    # Three pure terms can be checked independently, though not needed for C=0.
    single=[residuals[0][1].get(k,0) for k in ((0,3,0,0),(0,0,2,0))]
    single.append(residuals[7][1].get((0,0,0,2),0))
    assert all(single)
    assert set(d["C"])<=set(monomials(7))
    return dets,single,d,residuals,rows
def main():
    full=1
    print("degree 11 columns",*[".".join(map(str,k)) for k in monomials(11)],sep=" ")
    print("edge / layer determinants 1..11 / weight 11 minor / three pure coefficients")
    count=0
    for L in orbits():
        v,sv,*_=calculation(L[0])
        for x in v+sv:
            assert power(x,31**len(L))==x
            for j in range(len(L)):full=mul(full,power(x,31**j))
        count+=len(L)
        print("-".join(map(str,L[0])),*(encoding(x) for x in v+sv))
    assert count==99 and 0<full<31
    print("joint product over",count,"classes",full)
    print("PASS - 11 square systems, 24-row minor and three pure coefficients")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
