"""Boundary contractions and necessary plane and ruled-surface budgets."""
from functools import cache
from graph17 import cases, graphs
from collections import Counter


def matrix(g):
    return tuple(tuple(g.sq[i] if i==j else int(j in g.adj[i])
                       for j in range(g.n)) for i in range(g.n))


def drop(A,k,v):
    assert A[v][v]==k[v]==-1
    stay = [i for i in range(len(k)) if i!=v]
    return (tuple(tuple(A[i][j]+A[i][v]*A[j][v] for j in stay) for i in stay),
            tuple(k[i]-A[i][v] for i in stay))


def total(A,rows,cols):
    return sum(A[i][j] for i in rows for j in cols)


@cache
def moment(d,m):
    """Positive horizontal centers. The allowed weights are 1 through floor(d/2)."""
    if m < 0:
        return frozenset()
    choices={a*(d-a) for a in range(1,d//2+1)}
    values=[0]*(m+1)
    values[0]=1
    for i in range(m+1):
        if values[i]:
            for v in choices:
                if i+v<=m:
                    values[i+v] |= values[i]<<1
    return frozenset(j for j in range(m+1) if (values[m]>>j)&1)


def bounds(A,k,i,limit):
    """Necessary upper bound on the finite rank from the component i."""
    p=A[i][i]
    H=tuple(j for j,n in enumerate(A[i]) if j!=i and n>0)
    V=tuple(j for j,n in enumerate(A[i]) if j!=i and not n)
    d=sum(A[i][j] for j in H)
    kh=sum(k[j] for j in H)
    kv=sum(k[j] for j in V)
    hh=total(A,H,H)
    vv=total(A,V,V)
    hv=total(A,H,V)
    if p==1:
        if not H:
            return 0
        # Contracted marked curves start as smooth exceptional lines.
        if any(A[j][j]>=0 or A[j][j]+k[j]!=-2 for j in V):
            return 0
        # Count centers from the total multiplicity of all marked curves.
        linear,quad = 3*d+kh+kv, d*d-hh-2*hv-vv
        # y=sum multiplicities minus the indicator of a new marked exceptional.
        if linear<0 or quad<linear or (quad-linear)%2:
            return 0
        # N = finite rank + #H + #V. At least N-#V terms are positive.
        # For a given sum and positive count the maximal sum of squares is
        # reached by putting all surplus in a single term.
        return max((b for b in range(1,limit+1)
                if linear>=b+len(H) and (linear-b-len(H)+1)**2+b+len(H)-1>=quad),
                default=0)
    assert p==0
    if not H or d<1 or any(A[j][j]+k[j]!=-2 or A[j][j]>=0 for j in V):
        return 0
    M = d*(kh+2*d)+hh
    if M<0:
        return 0
    # The numerical limits merely skip optional filters on larger diagrams.
    if d>45 or M>1500:
        return limit
    choices=moment(d,M)
    if not choices:
        return 0
    pos=max(choices)
    if not V:
        return max((b for b in range(1,limit+1) if b+len(H)-1 in choices),default=0)
    components=-(vv+kv)//2
    if vv+kv!=-2*components or not 1<=components<=len(V):
        return 0
    # At most one retained vertical boundary curve per connected component.
    best=0
    for r in range(components+1):
        if kv+len(V)+r<0:
            continue
        # Every center lies on a currently marked curve. A center with h=0
        # must consume one of the kv+len(V)+r vertical incidences.
        best=max(best,1-len(H)+pos+kv+r)
    return max(0,min(best,limit))


def reduce_graph(G):
    start=matrix(G),tuple(G.K)
    limit=G.maxrank
    witness=None
    seen=set()
    stack=[(*start,tuple(range(G.n)),())]
    while stack:
        A,k,ids,order=stack.pop()
        if (A,k) in seen:
            continue
        seen.add((A,k))
        for i in range(len(k)):
            if A[i][i] in (0,1) and k[i]+A[i][i]==-2:
                new=bounds(A,k,i,G.maxrank)
                if new<limit:
                    witness=(order,ids[i],A[i][i])
                    limit=new
                if not limit:
                    return limit,witness
        for v in range(len(k)):
            if A[v][v]==k[v]==-1:
                b,m=drop(A,k,v)
                stack.append((b,m,ids[:v]+ids[v+1:],order+(ids[v],)))
    return limit,witness


def check_witness(G,witness):
    """Verify a particular sequence using the initial indices, independent of search."""
    A,k = matrix(G),tuple(G.K)
    ids=list(range(G.n))
    moves,curve,p = witness
    for v in moves:
        A,k=drop(A,k,ids.index(v))
        ids.remove(v)
    i=ids.index(curve)
    assert A[i][i]==p and k[i]+p==-2
    return bounds(A,k,i,G.maxrank)


def inspect():
    stats=Counter()
    for label,row,rec in cases():
        k=len(rec[0])
        if k>=3 or rec[3]:
            continue
        possible=[]
        for G in graphs(row,rec):
            if G.minrank>G.maxrank or G.H==1:
                continue
            upper,proof=reduce_graph(G)
            if proof:
                assert check_witness(G,proof)==upper
            print(" ",G.data,"bounds",G.minrank,upper,"proof",proof)
            stats[k,"total"]+=1
            stats[k,"better"]+=bool(proof)
            if upper>=G.minrank:
                possible.append((G.data[0],G.minrank,upper))
                stats[k,"kept"]+=1
        print(label,k,possible)
        stats[k,"rows"]+=bool(possible)
    print(sorted(stats.items()))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    inspect()
