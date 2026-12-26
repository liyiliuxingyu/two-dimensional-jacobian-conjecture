"""Count tuples of disjoint transpositions with labelled long product."""
from functools import lru_cache
from math import comb


def matchings(vs):
    if not vs:
        yield ()
        return
    i,*rest=vs
    yield from matchings(rest)
    for j in rest:
        for m in matchings([k for k in rest if k!=j]):
            yield ((i,j),)+m


def count(L,N,symmetric=False):
    ident=tuple(range(L))
    long=ident[1:]+(0,)
    def compose(p,q):
        return tuple(p[i] for i in q)
    shift=ident[L//2:]+ident[:L//2]
    assert not symmetric or L%2==0
    options={}
    for matching in matchings(ident):
        p=list(ident)
        for i,j in matching:
            p[i],p[j]=j,i
        p=tuple(p)
        if not symmetric or compose(p,shift)==compose(shift,p):
            options[p]=len(matching)
    @lru_cache(None)
    def rec(w,k,left):
        if k==1:
            return int(options.get(w)==left)
        return sum(rec(compose(p,w),k-1,left-d)
                   for p,d in options.items() if d<=left<=d+(k-1)*(L//2))
    return rec(long,N,L-1)


def formula(d,N):
    a=N*comb((d+1)*(N-1),d-1)
    assert a%d==0
    return a//d


for d in range(2,7):
    L=d+1
    for N in range(1,5):
        E=count(L,N)
        S=count(L,N,True) if d%2 else 0
        assert E==formula(d,N)
        if d%2:
            q=L//2
            assert S==((N-2)*q+2)*formula(q-1,N)
        assert (E-S)%L==2*S%L==0
        print("d,colors",d,N,"all,half-turn",E,S,"full,short orbits",(E-S)//L,2*S//L)


for r,k in [(2,3),(2,5),(3,4),(3,5),(4,5)]:
    N=comb(r+k,r)//(r+k)
    for d in range(2,81):
        E=formula(d,N)
        S=0 if d%2==0 else ((N-2)*((d+1)//2)+2)*formula((d-1)//2,N)
        assert (E-S)%(d+1)==(2*S)%(d+1)==0
        assert E<=comb((r+k)*d,r*d)//((r+k)*d)
    print("r,k,N",r,k,N,"orbit integrality and upper bound through d=80")
