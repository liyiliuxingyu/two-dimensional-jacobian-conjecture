"""G235--236. Recompute the low genera without G139a, G208 or G215."""
from collections import Counter
from math import ceil, floor
import sympy as S
from graph17 import Graph, chain, cases, graphs, coarse
from ruled17 import reduce_graph, check_witness
from cycle17 import search
from lattice17 import ranks
from axes17 import axial
from resolve17 import check_cases
from tree17 import inventory, deduce, loads, build
from many17 import split, slopes, profiles, coords


def vertical(R,i):
    if R.sq[i]!=0 or any(v is not None and R.c[j]<0 for j,v in enumerate(R.sq) if j!=i):
        return
    sections=R.adj[i]
    verticals={j for j,v in enumerate(R.sq) if v is not None and j!=i and j not in sections}
    while verticals:
        comp={min(verticals)}
        todo=list(comp)
        while todo:
            x=todo.pop()
            for y in (R.adj[x]&verticals)-comp:
                comp.add(y)
                todo.append(y)
        verticals-=comp
        if min(R.c[z] for z in comp)>=2:
            return sorted(comp)


def certify(gen,label,G,b,items,counts):
    for index,ch,bx,R,drop,why in check_cases(label,None,G,b,items):
        if why!='next':
            counts[why]+=1
            continue
        print('terminal',gen,label,G.data,b,bx,index,ch,items[index],drop)
        print([(i,x,R.c[i],sorted(R.adj[i])) for i,x in enumerate(R.sq) if x is not None])
        for i in range(len(R.sq)):
            comp=vertical(R,i)
            if comp:
                print('vertical',i,comp)
                counts['vertical']+=1
                break
        else:
            if (gen,label)==(3,(5,1)):
                assert (b,bx,ch,G.sq,G.poles)==(1,0,((5,),),[0,-2,-2,-2],[8,6,4,2])
                counts['cubic']+=1
            elif (gen,label)==(4,(9,2)):
                assert (b,bx,ch,G.sq,G.poles)==(2,1,((4,),),[1,-2,-2],[6,4,2])
                counts['two arcs']+=1
            else:
                assert (gen,label,b,bx)==(5,(16,2),2,1)
                assert R.sq[10]==3 and R.c[10]==-1 and R.adj[10]=={14}
                assert R.c[14]==8 and min(c for j,c in enumerate(R.c)
                                         if j!=10 and R.sq[j] is not None)>=2
                counts['three blows']+=1


def kzero(g,label,row,rec,counts):
    counts['K0']+=1
    for G in graphs(row,rec):
        counts['graphs']+=1
        reason=coarse(G)
        if reason!='next':
            counts[reason]+=1
            continue
        top,proof=reduce_graph(G)
        if proof:
            assert check_witness(G,proof)==top
            print('ruling',label,G.data,G.minrank,top,proof)
        if top<G.minrank:
            counts['bound']+=1
            continue
        assert G.H is not None
        pa,L=search(G,G.H)
        if pa>0:
            counts['cycle']+=1
            print('cycle',label,G.data,G.H,pa,L)
            continue
        for b,d,reason in ranks(G,top):
            if reason=='next':
                items=list(axial(G,b,row))
                counts['items']+=len(items)
                certify(g,label,G,b,items,counts)


def shapes(row,rec):
    pc=rec[0][0]
    if pc[2][1]==1:
        assert rec[1:]==(1,1,1)
        yield from inventory(row,pc)
    else:
        assert rec[1:]==(1,0,1) and pc[2][:3]==(2,2,3)
        base=build(row,pc,((2,2),(1,1)))
        for i in range(floor(base.ceiling)):
            sh=((2,)*(i+2),(1,1))
            G=build(row,pc,sh)
            assert G.ceiling==base.ceiling-i
            yield sh,i,0,G


def ksingle(g,label,row,rec):
    p,q,h,m=row[:4]
    counts=Counter()
    for sh,x,y,G in shapes(row,rec):
        counts['graph']+=1
        ok=deduce(row,G)
        if not ok:
            continue
        counts['rank']+=1
        T=coords(G,row)
        G.data=(sh,x,y)
        for J,c,top in loads(row,G,min(ok)):
            counts['loads']+=1
            small=tuple((i,a) for i,a in enumerate(J) if a)
            W=10-G.n+sum(v*(z+k) for v,z,k in zip(c,J,G.K))
            for b in ok:
                if b>top:
                    continue
                for tags in split(G,small,b,m):
                    if len(tags)==1 and 2*(tags[0][1]+1)>m:
                        continue
                    if all(s==1 for v,s,l in tags) and m-1-b>q*h:
                        continue
                    counts['tags']+=1
                    if not slopes(G,J,c,tags):
                        continue
                    for data,A in profiles(G,b,c,tags,W,T):
                        counts['kept']+=1
                        G.poles=list(c)
                        assert len(small)==1 and min(c)>=0
                        G.root,G.H=small[0]
                        pa,L=search(G,G.H)
                        if pa>0:
                            print('tree cycle',G.data,b,small,pa,L)
                            counts['cycle']+=1
                            continue
                        tt=tuple((s,v[0][1],a) for v,s,a in tags)
                        certify(g,label,G,b,[(tt,data,A)],counts)
    print('K1single',g,label,sorted(counts.items()))


def double(row,rec):
    p,q,h,m=row[:4]
    assert (p,q,h,m)==(3,2,6,6) and rec[1:]==(1,1,1)
    assert all(x[2][:3]==(1,1,2) for x in rec[0])
    for a in (3,4):
        for n in (1,a-1):
            for j in range(3):
                r=2*(n+a*j)
                zc=1+5*a-r
                if zc<2:
                    continue
                G=Graph()
                G.vertex('Z',None,a,zc)
                for t in rec[0]:
                    prev=0
                    for x in list(range(n,0,-1))+[1]*j:
                        i=G.vertex('M',None,x,None,prev)
                        prev=i
                    G.main(p,q,i,t)
                prev=0
                for x in chain(a,2 if a==4 else n):
                    prev=G.vertex('T',None,x,None,prev)
                for i,x in enumerate(G.sq):
                    if x is None:
                        G.sq[i]=-sum(G.mu[v] for v in G.adj[i])/G.mu[i]
                assert all(x.denominator==1 for x in G.sq)
                G.sq=list(map(int,G.sq))
                G.K=[-x-2 for x in G.sq]
                G.det,k=G.solve(G.K)
                G.n=len(G.sq)
                print('double',(a,n,j),'square',G.sq,'det',G.det)
                if (-1)**(G.n-1)*G.det<=0:
                    continue
                G.maxrank=m-2
                G.proj=sum(x*y for x,y in zip(G.K,k))
                lo=max(1,11-G.n-ceil(G.proj))
                top,witness=reduce_graph(G)
                if witness:
                    assert check_witness(G,witness)==top
                print('proj',G.proj,'ranks',lo,top,witness)
                if lo>top:
                    continue
                assert n==a-1 and j==0
                for iz in ([2] if a==3 else [0,1]):
                    I=[0]*G.n
                    I[0]=iz
                    I[prev]=(h-iz*a)//int(G.mu[prev])
                    G.poles=G.solve([v-w for v,w in zip(I,G.K)])[1]
                    assert all(x.denominator==1 for x in G.poles) and G.poles[0]==zc
                    G.poles=list(map(int,G.poles))
                    N=a-1
                    L=((4,3,2,1,3,2,1,3,2) if a==3 else (4,3,3,2,1,3,3,2,1,2))
                    pa=1+sum(x*(y+z) for x,y,z in zip(L,G.mul(L),G.K))//2
                    th=[(N+1)*x-c for x,c in zip(L,G.poles)]
                    assert pa>=1 and max(th)<=N and max(I)<=N
                    if I[0] and I[prev]:
                        assert I[0]+max(0,th[prev])<=N
                    print('cycle',G.poles,'I',I,'genus',pa,'N',N,L)


def cubic():
    w,d,t,e,a,z,x=S.symbols('w d t e a z x')
    E=e+t*w**2
    D=-e**2/4+d*w+z*w**2+x*w**3+a*w**4
    F=2*w*D*D.diff(w)-3*D**2+(d*w-3*e*E/2+3*E**2/2)*D
    F+=-3*E**4/16+3*e*E**3/8-3*d*w*E**2/4-e*z*w**2*E/2-d*z*w**3
    f,g,h=(S.factor(F.expand().coeff(w,i)) for i in (8,7,5))
    print('cubic',f,g,h)
    assert S.simplify(f.subs(a,-3*t**2/16))!=0
    assert S.simplify(f.subs(a,-3*t**2/20))!=0
    assert S.expand(g-x*(16*a+3*t**2)/2)==0
    assert S.expand(h.subs(x,0)-d*(20*a+3*t**2)/4)==0


def inspect():
    for g in (2,3,4,5):
        counts=Counter()
        for label,row,rec in cases(g):
            counts['inputs']+=1
            k=len(rec[0])
            if k>=3:
                assert rec[-1]==0
                counts['G203h']+=1
            elif rec[-1]==0:
                kzero(g,label,row,rec,counts)
            elif k==1:
                ksingle(g,label,row,rec)
                counts['K1single']+=1
            else:
                assert g==5 and label==(2,2)
                double(row,rec)
                counts['K1double']+=1
        print('G',g,sorted(counts.items()))
    cubic()


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    inspect()
