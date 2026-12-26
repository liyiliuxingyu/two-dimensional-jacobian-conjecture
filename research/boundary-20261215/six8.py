"""Single double boundary in the six-sheet row."""
from collections import Counter
import audit8 as a

if not __debug__:
    raise RuntimeError("Enable assertions")
a.configure(6)
P = (1,0,3,4,5,2)
stabilizer = tuple(h for h in a.group if a.change(P,h)==P)
def outside():
    # One outer branch disk. The total cycle type inside is either
    # (3,1,1,1) or (2,2,1,1). Close each boundary by its lifted meridian.
    rels, _ = a.presentation(((5,4),))
    for typ in [(1,1,1,3),(1,1,2,2)]:
        counts=Counter()
        for D in a.group:
            if any(a.change(D,h)<D for h in stabilizer):
                continue
            reps=P,D
            if not a.connected(reps) or not all(a.identity(reps,r) for L in rels for r in L):
                continue
            cycles,seen=[],set()
            for u in a.vertices:
                if u in seen:
                    continue
                v=u
                c=[]
                while v not in seen:
                    c.append(v);seen.add(v)
                    v=a.inverse(D)[v]
                cycles.append(c)
            if tuple(sorted(map(len,cycles)))!=typ:
                continue
            rows,edge=[],{}
            comp=list(a.vertices)
            for i,p in enumerate(reps,1):
                for u in a.vertices:
                    v=a.inverse(p)[u]
                    if comp[u]!=comp[v]:
                        comp=[comp[u] if w==comp[v] else w for w in comp]
                    else:
                        edge[i,u]=len(edge)
            def lift(u,word):
                row=[0]*len(edge)
                v=u
                for i in word:
                    if i<0:
                        v=reps[-i-1][v]
                    r=edge.get((abs(i),v))
                    if r is not None:
                        row[r]+=1 if i>0 else -1
                    if i>0:
                        v=a.inverse(reps[i-1])[v]
                assert v==u
                return row
            rows=[lift(u,r) for u in a.vertices for L in rels for r in L]
            rows.extend(lift(c[0],(2,)*len(c)) for c in cycles)
            counts[a.order(rows)]+=1
        assert counts=={3:2}
        print("outer",typ,dict(counts))

outside()
for u in range(-19,8,6):
    ps,series,delta,h=a.geometry(10,(8,32+u))
    assert ps==(8,u)
    rels,B=a.presentation(series)
    counts=Counter()
    for reps in a.find(rels,(P,),stabilizer):
        edge,M,z,x=a.lift(reps,rels,B,h)
        assert len(a.pivots(M))==len(edge)-1
        A=a.order(M+[z])
        C=a.order(M+[x])
        assert C*6==A*(21+u)
        counts[A,C]+=1
    assert counts=={(3,(21+u)//2):6}
    print(u,delta,h,dict(counts))
