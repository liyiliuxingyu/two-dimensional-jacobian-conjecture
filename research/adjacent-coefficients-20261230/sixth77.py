"""Sixth-degree leading coefficient of a quadratic coordinate, exact Q certificate."""
from flint import fmpq_mpoly_ctx, fmpq, fmpq_mat, fmpq_poly

ctx=fmpq_mpoly_ctx.get(('C1','C2','C3'))
X=list(ctx.gens())
one,zero=ctx.constant(1),ctx.constant(0)
def co(a,i):
    return a[i] if 0<=i<len(a) else zero
def mul(A,B,n):
    return sum((a*co(B,n-i) for i,a in enumerate(A)),zero)
C=[one]+X
H=[one]
def rest(i):
    return sum(((1+5*a-2*i)*u*co(H,i-a) for a,u in enumerate(C) if a>0),zero)
def rem(i):
    return mul(H,H,i)-sum((a*mul(C,C,i-1-k) for k,a in enumerate(C)),zero)
for i in range(1,9):
    inv=fmpq(1,2*i-1)
    if 4<=i<=5:
        C.append(-(rem(i)+2*rest(i)*inv)/(2*(1+3*i)*inv))
    H.append(rest(i)*inv)
    if i in (4,5):assert rem(i)==zero
eqs=[(i,rem(i)) for i in range(6,13)]
def mon(d):
    return [(a,b,k) for k in range(d//3+1) for b in range((d-3*k)//2+1) for a in range(d-3*k-2*b+1)]
def wt(t):return t[0]+2*t[1]+3*t[2]
def lin(d):
    cols=sorted(mon(d),key=lambda x:(wt(x),x),reverse=True)
    idx={x:j for j,x in enumerate(cols)}
    rows=[(shift,ff) for i,f in eqs for ff in [list(f.terms())] for shift in mon(d-i)]
    table=fmpq_mat(len(rows),len(cols))
    for i,(shift,ff) in enumerate(rows):
        for m,c in ff:
            table[i,idx[tuple(j+k for j,k in zip(m,shift))]]=c
    red,r=table.rref()
    piv={}
    for j in range(r):
        k=next(k for k in range(j,len(cols)) if red[j,k])
        assert red[j,k]==1
        piv[k]=j
    free=[k for k in range(len(cols)) if k not in piv]
    print('weight, rows, cols, rank, nullity, top free weight',d,len(rows),len(cols),r,len(free),wt(cols[free[0]]))
    return red,cols,idx,piv,free

red,cols,idx,piv,free=lin(15)
def action(f):
    n=len(free)
    table=fmpq_mat(n,n)
    for i,j in enumerate(free):
        for exp,c in f.terms():
            x=tuple(a+b for a,b in zip(cols[j],exp))
            k=idx[x]
            if k in piv:
                for r,v in enumerate(free): table[i,r]-=c*red[piv[k],v]
            else:table[i,free.index(k)]+=c
    return table
A,B,D=[action(f) for f in X]
P=action(C[5])
M=P*P
assert M.rank()==2
Id=action(one)
assert Id.det()==1 and (0,0,0) in [cols[j] for j in free]
def lin_expr(H):
    u=(A*M).entries();v=M.entries();w=(H*M).entries()
    i,j=next((i,j) for i in range(len(u)) for j in range(i+1,len(u)) if u[i]*v[j]!=u[j]*v[i])
    delta=u[i]*v[j]-u[j]*v[i]
    a=(w[i]*v[j]-w[j]*v[i])/delta
    b=(u[i]*w[j]-u[j]*w[i])/delta
    assert H*M==(a*A+b*Id)*M
    return fmpq_poly([b,a])
T=fmpq_poly([0,1])
psi=T*T-lin_expr(A*A)
second=lin_expr(B)
third=lin_expr(D)
print('necessary quadratic',psi.numer())
print('second',second)
print('third',third)

def val(f):
    return sum((c*T**int(i)*second**int(j)*third**int(k)
                for (i,j,k),c in f.terms()),0*T)%psi
def reduce(f): return f%psi
C0=[val(f) for f in C]
assert C0[0]==1 and len(C0)==6
gcd,ic,ip=C0[5].xgcd(psi)
assert gcd==1 and (ic*C0[5]+ip*psi)==1
der=[i*f for i,f in enumerate(C0) if i]
src=[0*T]*3+[reduce(sum((der[j]*der[i-j] for j in range(5) if 0<=i-j<5),0*T)) for i in range(9)]
G=[0*T]*7
for k in range(6,-1,-1):
    G[k]=reduce(src[k+5]*ic)
    for i in range(6):
        src[k+i]=reduce(src[k+i]-G[k]*C0[i])
    assert src[k+5]==0
a,b,cc=C0[1:4]
f0,f1,f2=G[1],reduce(2*G[2]),reduce(3*(G[3]-a*a))
assert (val(H[1])-4*a)%psi==0
# Each row has the form q0+s*q1=0, s=R^2.
m00=reduce(-8*a*f0-4*f1)
m01=reduce(3*f0*f0)
m10=reduce(-4*b*f0-8*a*f1-4*f2+4*a*a)
m11=reduce(f0*(f1+4*a*f0)+3*f0*f1)
det=reduce(m00*m11-m01*m10)
print('constant-row minor gcd',det.gcd(psi))
assert det.gcd(psi)==1
