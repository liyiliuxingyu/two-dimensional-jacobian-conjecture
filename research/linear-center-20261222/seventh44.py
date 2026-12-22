"""G1652. Degree 14, parity and constant Wronskian."""
from functools import cache
from flint import nmod_mpoly_ctx,nmod_mat

if not __debug__:
    raise RuntimeError("Enable assertions")

def data(p,N):
    assert N==4
    ell=17
    ctx=nmod_mpoly_ctx.get(tuple("abcdefghi"[:N]),p)
    k=[ctx.constant(1)]+list(ctx.gens())
    u,h,y=[k[0]],[k[0]],[k[0]]
    for i in range(1,ell):
        u.append(-pow(ell+6*i,-1,p)*sum((ell+6*i-5*j)*k[j]*u[i-j] for j in range(1,min(i,N)+1)))
        h.append(-pow(i,-1,p)*sum((i+j)*u[j]*h[i-j] for j in range(1,i+1)))
        y.append(-sum(u[j]*y[i-j] for j in range(1,i+1)))
    return k,h,y

@cache
def mons(d,r):
    if d<0: return ()
    if r==0: return ((),) if d==0 else ()
    return tuple(x+(j,) for j in range(d//r+1) for x in mons(d-r*j,r-1))

def direct(eqs,weight,p):
    assert weight%12==0
    index={a:i for i,a in enumerate(mons(weight,N))}
    rows=sum(len(mons(weight-d,N)) for d,Q in eqs)
    mat=nmod_mat(rows,len(index),p)
    i=0
    for d,Q in eqs:
        items=tuple((tuple(a),int(c)) for a,c in Q.to_dict().items())
        assert all(sum(j*v for j,v in enumerate(a,1))==d for a,_ in items)
        for b in mons(weight-d,N):
            for a,c in items:
                mat[i,index[tuple(x+y for x,y in zip(a,b,strict=True))]]=c
            i+=1
    assert i==rows
    rank=mat.rank()
    assert rank==len(index)
    return rows,len(index),rank



N=4
for p in (157,163):
    print('prime',p)
    k,h,y=data(p,N)
    U,V,W,Z=y[4:8]
    A=94*U**3*V*W*Z-363*U**3*W**3-114*U**2*V**3*Z+1251*U**2*V**2*W**2-1603*U*V**4*W+735*V**6
    for weight,d,P in [(24,4,U),(24,5,V),(24,6,W),(24,12,V*Z-W**2),(24,10,3*U*W-5*V**2),(36,30,A)]:
        print(weight,d,*direct([(i,h[i])for i in range(8,17)]+[(d,P)],weight,p))
