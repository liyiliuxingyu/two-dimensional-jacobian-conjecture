"""Pole bounds and positive arithmetic genus certificates. See G225."""
from collections import Counter
from graph17 import cases, graphs, coarse
from ruled17 import reduce_graph


def search(G, N):
    """Maximize L(L+K) on the nonzero box, by tree dynamic programming."""
    assert N>=1
    cap=[(c+N)//(N+1) for c in G.poles]

    def branch(i, prev):
        children = [branch(j,i) for j in sorted(G.adj[i]) if j!=prev]
        states = {}
        for x in range(cap[i]+1):
            w=(x, bool(x))
            local = {w:(G.sq[i]*x*(x-1)-2*x,((i,x),))}
            for child in children:
                step = {}
                for (_,used),(value,vec) in local.items():
                    for (y,nonempty),(p,v) in child.items():
                        idx=(x,used or nonempty)
                        pair=(value+p+2*x*y,vec+v)
                        if idx not in step or step[idx]<pair:
                            step[idx]=pair
                local=step
            states.update(local)
        return states

    high,pairs=max(pair for (x,b),pair in branch(0,-1).items() if b)
    assert sorted(i for i,x in pairs)==list(range(G.n))
    L=tuple(dict(pairs)[i] for i in range(G.n))
    assert sum(x*(a+b) for x,a,b in zip(L,G.mul(L),G.K))==high
    assert high%2==0
    return high//2+1,L


def post_ruling():
    for label,row,rec in cases():
        k=len(rec[0])
        if k>=3 or rec[3]:
            continue
        for G in graphs(row,rec):
            if coarse(G)!="next":
                continue
            top,_=reduce_graph(G)
            if top>=G.minrank:
                yield label,row,rec,G,top


def certificate(label,G):
    if G.H is None:
        assert label==(3,1)
        assert G.n==10 and G.sq==[-2]*10
        # Lower bound for the poles. The last component may have order zero.
        F=(6,5,4,3,2,1,0,3,4,2)
        assert G.mul(F)==[0]*6+[1,0,0,0]
        return 1,F
    return search(G,G.H)


def inspect():
    counts=Counter()
    kept=set()
    for label,row,rec,G,top in post_ruling():
        k=len(rec[0])
        pa,L=certificate(label,G)
        reason="cycle" if pa>=1 else "next"
        print(label,G.data,reason,"N",G.H or 6,"genus",pa,"L",L)
        counts[k,reason]+=1
        if pa<1:
            kept.add((k,label))
    for k in (1,2):
        a=sorted(l for i,l in kept if i==k)
        print(k,len(a),"allocations",a)
    print(sorted(counts.items()))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    inspect()
