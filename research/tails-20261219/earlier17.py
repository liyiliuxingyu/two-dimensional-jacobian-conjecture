"""Recheck the four inputs of G215 via the volume 17 criteria alone."""
from graph17 import cases,graphs,coarse
from ruled17 import reduce_graph,check_witness
from cycle17 import search
from lattice17 import ranks
from axes17 import axial
from resolve17 import check_cases
from energy17 import types,energy,inverse
from collections import Counter


def inspect():
    rows=set()
    total=Counter()
    for label,row,rec in cases(5):
        if label[0] not in (9,13,29,34) or len(rec[0])!=1:
            continue
        assert rec[-1]==0
        rows.add(label[0])
        print('G5',label,row,rec)
        G,=graphs(row,rec)
        assert G.H and G.H>1
        print("square",G.sq,"poles",G.poles,"projection",G.proj,"det",G.det,"ranks",G.minrank,G.maxrank)
        if coarse(G)!='next':
            print(coarse(G))
            continue
        limit,witness=reduce_graph(G)
        if witness:
            assert check_witness(G,witness)==limit
        print('ruling',limit,witness)
        if limit<G.minrank:
            continue
        pa,L=search(G,G.H)
        if pa>0:
            assert all(0<=u and (G.H+1)*u<=c+G.H for u,c in zip(L,G.poles))
            print('positive arithmetic genus',pa,L)
            continue
        d,M=inverse(G)
        for b,a,why in ranks(G,limit):
            if why!='next':
                print('rank',b,'determinant',a,why)
                continue
            items=list(axial(G,b,row))
            found=set()
            for tags in types(((G.root,G.H),),G,row[3],b,True):
                if len(tags)==1 and tags[0][0][0][1]==1:
                    continue
                if all(s==1 for v,s,l in tags) and row[3]-1-b>row[1]*row[2]:
                    continue
                short=tuple((s,v[0][1],l) for v,s,l in tags)
                for data,A in energy(tags,b,d,M,G.poles,G.weight-b,True):
                    found.add((short,data,A))
            assert found==set(items)
            counts=Counter()
            for idx,ch,bx,R,order,why in check_cases(label,row,G,b,items):
                counts[why]+=1
                if R is not None:
                    assert why in ('zero','torsion')
                    print(" contact",items[idx],"branch",ch,"bX",bx,"drop",order)
                    print(" final",[(i,x,R.c[i],sorted(R.adj[i]))
                                     for i,x in enumerate(R.sq) if x is not None])
            print("rank",b,"determinant",a,"size",len(items),sorted(counts.items()))
            total.update(counts)
            total['items']+=len(items)
    assert rows=={9,13,29,34}
    print('all',sorted(total.items()))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    inspect()
