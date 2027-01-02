"""Degree-eight leading coefficient. All steps in characteristic zero."""
from flint import fmpq_mpoly_ctx, fmpq, fmpq_mat
from functools import lru_cache
from flint import fmpq_poly
n=4
ctx=fmpq_mpoly_ctx.get(tuple('d'+str(i) for i in range(1,n+1)))
E=[ctx.constant(1)]+list(ctx.gens())
zero=ctx.constant(0)
def mul(A,B,n):return sum((u*B[n-i] for i,u in enumerate(A) if 0<=n-i<len(B)),zero)
C=[E[0]]
def compute():
    H=[sum(((1+3*i-(k-i))*c*E[k-i] for i,c in enumerate(C) if 0<=k-i<len(E)),zero) for k in range(3*n)]
    CC=[mul(C,C,i) for i in range(4*n-1)]
    return H,lambda i:mul(H,H,i)-(E[i] if i<=n else zero)-mul(C,CC,i-1)
for i in range(1,2*n):
    H,eq=compute()
    C.append(-eq(i)/fmpq(2*(3*i+1)))
H,eq=compute()
assert all(eq(i)==zero for i in range(2*n))
eqs=[(6,16*C[5]-6912*E[4]*E[2]-2907*E[3]**2),(7,C[6]-513*E[3]*E[4]),(8,C[7]-324*E[4]**2)]+[(i,eq(i)) for i in range(2*n,6*n-1)]
@lru_cache(None)
def exps(d,k=n):
    if d<0:return []
    if k==0:return [()]
    return [t+(i,) for i in range(d//k+1) for t in exps(d-i*k,k-1)]
def wt(a):return sum((i+1)*v for i,v in enumerate(a))
def indices(d):
    cols=sorted(exps(d),key=lambda x:(wt(x),x),reverse=True)
    pos={t:i for i,t in enumerate(cols)}
    rows=[(t,terms) for i,f in eqs if i<=d for terms in [list(f.terms())] for t in exps(d-i)]
    return cols,pos,rows

def reduce(d):
    cols,pos,rows=indices(d)
    N=len(cols)
    T=fmpq_mat(len(rows),N)
    for i,(t,terms) in enumerate(rows):
        for m,c in terms:
            T[i,pos[tuple(a+b for a,b in zip(t,m))]]=c
    R,r=T.rref()
    piv={next(k for k in range(i,N) if R[i,k]):i for i in range(r)}
    free=[k for k in range(N) if k not in piv]
    print("Q, weight, rows, columns, rank, free, highest free weight",d,len(rows),N,r,len(free),wt(cols[free[0]]))
    assert wt(cols[free[0]])+7<=d and cols[free[-1]]==(0,)*n
    def act(f):
        B=fmpq_mat(len(free),len(free))
        for i,j in enumerate(free):
            for m,c in f.terms():
                k=pos[tuple(a+b for a,b in zip(cols[j],m))]
                if k in piv:
                    for l,v in enumerate(free):
                        B[i,l]-=c*R[piv[k],v]
                else:B[i,free.index(k)]+=c
        return B
    A=[act(x) for x in E]
    F=act(C[-1])
    P=F*F
    print('Q ranks at C7 and its square',F.rank(),P.rank())
    assert P.rank()==5
    powers=[P]
    for _ in range(5):powers.append(A[1]*powers[-1])
    size=len(free)
    def out(M):return M.entries()
    G=fmpq_mat([out(M) for M in powers[:5]])
    R,r=G.rref()
    assert r==5
    cols2=[next(j for j in range(i,size**2) if R[i,j]) for i in range(5)]
    inv=fmpq_mat([[G[i,j] for j in cols2] for i in range(5)]).inv()
    def exp(M):
        B=out(M)
        v=(fmpq_mat([[B[i] for i in cols2]])*inv).entries()
        assert M==sum((powers[i]*c for i,c in enumerate(v)),fmpq_mat(size,size))
        return fmpq_poly(v)
    x=fmpq_poly([0,1])
    f=x**5-exp(powers[-1])
    images=[exp(m*P) for m in A]
    print('defining polynomial',f.numer())
    print('primitive factors',sorted((g.degree(),str(g),int(i)) for g,i in f.numer().factor()[1]))
    print('reconstruction',*images,sep='\n')
    return f,images
f,images=reduce(15)

assert images[:2]==[1,fmpq_poly([0,1])]
def specialize(g):
    r=fmpq_poly([])
    for m,b in g.terms():
        t=fmpq_poly([b])
        for i,v in enumerate(m):t=t*images[i+1]**int(v)%f
        r+=t
    return r%f
cs,hs=[specialize(g) for g in C],[specialize(g) for g in H]
unit=fmpq_poly([1])
assert f.gcd(f.derivative())==unit and f.gcd(cs[-1]*hs[-1]*images[-1])==unit
assert len(cs)==8 and len(hs)==12 and cs[0]==hs[0]==unit
def product(u,v,i):
    return sum((b*v[i-j] for j,b in enumerate(u) if 0<=i-j<len(v)),unit*0)%f
cc=[product(cs,cs,i) for i in range(15)]
for m in range(23):
    small=images[m] if m<=4 else unit*0
    assert (product(hs,hs,m)-product(cs,cc,m-1)-small)%f==0
    coeff=sum(((1+3*i-2*(m-i))*c*hs[m-i] for i,c in enumerate(cs)
               if 0<=m-i<len(hs)),unit*0)
    assert coeff%f==int(m==0)
print("Verified modulo the squarefree quintic: C7 H11 E4 units, both identities.")
for _,h in sorted((g.degree(),g) for g,_ in f.numer().factor()[1]):
    print("degree",h.degree(),"d2, d3, d4")
    for a in images[2:]:print(a%fmpq_poly(h))

# Compare the two reduced coordinate tables used for the remaining rows.
factors={2:[264925,-12314320,150568768],3:[-12319,886776,-21614592,179830784]}
values={2:[['1'], ['0', '1'], ['84808911/56613856768', '-387044619/35383660480'], ['80377483005/2378425966876736', '-908905188753/1486516229297960'], ['3203353725903/21035988464041291552', '-43534370227149/13147492790025807220']],
        3:[['1'], ['0', '1'], ['1229/9035776', '52051/1129472', '-706/1103'], ['1419251/28336193536', '-4732019/3542024192', '118491/13836032'], ['6733184851/5687187387449344', '-35293297107/710898423431168', '1531235883/2776946966528']]}

f2,f3=[fmpq_poly(factors[d]) for d in (2,3)]
assert f2*f3==fmpq_poly(f.numer())
for d,modulus in [(2,f2),(3,f3)]:
    tab=[fmpq_poly([fmpq(u) for u in t]) for t in values[d]]
    assert tab==[g%modulus for g in images]
    assert tab[-2].gcd(modulus)==1
print("Both tables match the rational reconstruction; E3 is also a unit.")
