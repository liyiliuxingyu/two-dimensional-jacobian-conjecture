"""G1614-1615. Direct full-column-rank tests over F_157."""
from functools import cache
from flint import nmod_mpoly_ctx,nmod_mat

if not __debug__:
    raise RuntimeError("Enable assertions")

def data(p):
    ctx=nmod_mpoly_ctx.get(tuple("abcde"),p)
    k=[ctx.constant(1)]+list(ctx.gens())
    u,h,y=[k[0]],[k[0]],[k[0]]
    for i in range(1,22):
        u.append(-pow(22+6*i,-1,p)*sum((22+6*i-5*j)*k[j]*u[i-j] for j in range(1,min(i,5)+1)))
        h.append(-pow(i,-1,p)*sum((i+j)*u[j]*h[i-j] for j in range(1,i+1)))
        y.append(-sum(u[j]*y[i-j] for j in range(1,i+1)))
    return k,h,y

@cache
def mons(d,r=5):
    if d<0: return ()
    if r==0: return ((),) if d==0 else ()
    return tuple(x+(j,) for j in range(d//r+1) for x in mons(d-r*j,r-1))

def direct(eqs,weight,p):
    index={a:i for i,a in enumerate(mons(weight))}
    rows=sum(len(mons(weight-d)) for d,Q in eqs)
    mat=nmod_mat(rows,len(index),p)
    i=0
    for d,Q in eqs:
        items=tuple((tuple(a),int(c)) for a,c in Q.to_dict().items())
        assert all(sum(j*v for j,v in enumerate(a,1))==d for a,_ in items)
        for b in mons(weight-d):
            for a,c in items:
                mat[i,index[tuple(x+y for x,y in zip(a,b,strict=True))]]=c
            i+=1
    assert i==rows
    rank=mat.rank()
    assert rank==len(index)
    return rows,len(index),rank

if __name__=="__main__":
    p=157
    k,h,y=data(p)
    print("prime",p)
    goals=(22,24,25)
    assert all(any(d%w==0 for d in goals) for w in range(1,6))
    for j in (5,6):
        eqs=[(i,h[i]) for i in range(10,22)]+[(j,y[j])]
        for d in goals:
            print("root index",j,"weight",d,"rows cols rank",*direct(eqs,d,p))
