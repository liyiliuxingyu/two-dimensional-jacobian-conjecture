"""G3563-65. Exhaust all injections into candidate, spare and external points."""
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
    a,b,y,d,e,outside=(list(range(j*r,(j+1)*r)) for j in range(6))
    active=y+d+e+outside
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
    Q=cycles(zip(a,b,y))
    pi=cycles(list(zip(a,y))+list(zip(d,e)))
    da=cycles(zip(d,e,a))
    ad=cycles(zip(a,y,d))
    for v in permutations(active,r):
        P=cycles(zip(a,b,v))
        R=multiply(Q,P)
        S=[j for j in I if y[j] not in v]
        T=[i for i in I if v[i] not in y]
        assert len(S)==len(T)
        K=multiply(R,multiply(R,R))
        assert K==cycles([(a[j],y[j]) for j in S]+[(b[i],v[i]) for i in T])
        J=multiply(K,conj(pi,K))
        U=multiply(J,J)
        Ua=conj(inverse(Q),U)
        Uy=conj(Q,U)
        testword=multiply(multiply(Ua,inverse(Uy)),multiply(U,inverse(Ua)))
        single=[v.index(next(x for x in (d[j],e[j]) if x in v))
                for j in I if (d[j] in v)!=(e[j] in v)]
        both=[j for j in I if d[j] in v and e[j] in v]
        assert testword==cycles((a[i],b[i],y[i]) for i in single)
        if not single:
            assert comm(J,da)==cycles((d[j],e[j],a[j]) for j in both)
            if not both:
                assert comm(K,ad)==cycles((a[j],y[j],d[j]) for j in S)
        case="single" if single else "pair" if both else "spare"
        hist[case]+=1
        if 0<len(S)<r:
            hit=single or both or S
            assert 0<len(hit)<r
    assert sum(hist.values())==perm(len(active),r)
    print(r,dict(sorted(hist.items())),sum(hist.values()))

for size in range(1,5):
    test(size)
