"""An independent recurrence with a product of exact power series.
Compare it to the first recurrence, then check a different weight at a second prime.
"""
from pathlib import Path
import sys
from flint import nmod_mpoly_ctx
from nonzero44 import data
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"six-20261221"))
from graded34 import graded,monomials

if not __debug__:
    raise RuntimeError("Enable assertions")

def alt(p):
    ctx=nmod_mpoly_ctx.get(tuple("abcde"),p)
    k=[ctx.constant(1)]+list(ctx.gens())
    h=[k[0]]
    y=[k[0]]
    for i in range(1,22):
        # d=kh+(k'h-3kh')t/22=h*y, y^2=h.
        uv=sum(y[j]*y[i-j] for j in range(1,i))
        tail=sum(h[j]*y[i-j] for j in range(1,i))
        left=sum((22+4*j-3*i)*k[j]*h[i-j] for j in range(1,min(i,5)+1))
        hi=pow(11+3*i,-1,p)*(left+11*uv-22*tail)
        yi=pow(2,-1,p)*(hi-uv)
        h.append(hi)
        y.append(yi)
        assert sum(y[j]*y[i-j] for j in range(i+1))==hi
        assert sum((22+4*j-3*i)*k[j]*h[i-j] for j in range(min(i,5)+1))==22*sum(
                   h[j]*y[i-j] for j in range(i+1))
    return k,h,y

def item(r,f):
    return r,{tuple(m):int(c) for m,c in f.to_dict().items()}

if __name__=="__main__":
    w=(1,2,3,4,5)
    p=163
    k,h,y=alt(p)
    assert (k,h,y)==data(p)
    print("independent recurrence, coefficients through 21 agree, prime",p)
    for j in (5,6):
        e=[item(i,h[i]) for i in range(10,22)]+[item(j,y[j])]
        bound,peaks=graded(w,e,p,60)
        print("root index",j,"weight",60,"columns",len(monomials(w,60)),
              "peaks",*peaks,"remaining",bound)
        assert bound==0
