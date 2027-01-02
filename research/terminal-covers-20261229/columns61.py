"""G3492–3493 on all injections for five columns, including points outside."""
from itertools import permutations
from math import perm
from collections import Counter

def multiply(p,q):
    return tuple(map(p.__getitem__,q))

def inverse(p):
    q=list(p)
    for i,x in enumerate(p):
        q[x]=i
    return tuple(q)

def conj(p,q):
    return multiply(multiply(p,q),inverse(p))

def comm(p,q):
    return multiply(conj(p,q),inverse(q))

def test(r):
    I=list(range(r))
    n=6*r
    a,b,c,y,d,outside=(list(range(j*r,(j+1)*r)) for j in range(6))
    active=y+d+outside
    hist=Counter()
    def cycles(pieces):
        p=list(range(n))
        used=set()
        for cyc in pieces:
            assert len(set(cyc))==len(cyc) and used.isdisjoint(cyc)
            used.update(cyc)
            for u,v in zip(cyc,cyc[1:]+cyc[:1]):
                p[u]=v
        return tuple(p)
    Q=cycles(zip(y,b,c))
    L=cycles(zip(a,c,d))
    J=cycles(zip(a,b,d))
    V=cycles(zip(a,d,y))
    for images in permutations(active,r):
        pairs=[(i,y.index(k)) for i,k in enumerate(images) if k in y]
        P=cycles(list(zip(a,images))+list(zip(b,c)))
        C=conj(P,Q)
        assert all(C[c[i]]==b[i] and C[d[i]]==d[i] for i in I)
        for i,k in enumerate(images):
            assert C[a[i]]==(c[y.index(k)] if k in y else a[i])
        T=multiply(conj(C,L),inverse(J))
        assert T==cycles((a[i],c[j],b[i]) for i,j in pairs)
        W=comm(inverse(T),V)
        assert W==cycles((a[i],b[i],d[i]) for i,j in pairs)
        assert (W==J)==(set(images)==set(y))
        hist[len(pairs)]+=1
    assert sum(hist.values())==perm(3*r,r)
    print("rows",r,"injections",sum(hist.values()),"hit frequencies",sorted(hist.items()))

if __name__=="__main__":
    for r in range(1,5):
        test(r)
