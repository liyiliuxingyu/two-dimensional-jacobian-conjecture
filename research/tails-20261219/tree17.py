"""One outer component of genus-one internal piece. G231."""
from graph17 import Graph, chain, cases, Q
from math import gcd, floor, lcm, ceil
from itertools import product
from collections import Counter


def one():
    for label,row,rec in cases():
        if len(rec[0])==1 and rec[-1]:
            assert rec[1:]==(1,1,1)
            yield label,row,rec[0][0]


def skeletons(t):
    def legs(seq,m):
        if len(seq)>1 and seq[-1]==m:
            yield seq
        for v in range(1,max(t,m)+1):
            a=seq[-1]
            if v==a or gcd(a,v)!=1:
                continue
            if len(seq)>1 and ((seq[-2]+v)%a or seq[-2]+v<2*a):
                continue
            yield from legs(seq+(v,),m)
    for m,ends in [(2,(1,1,1)),(3,(1,1)),(4,(1,2)),(6,(2,3)),(2,(1,0))]:
        for seq in legs((t,),m):
            for children in product(*[([i for i in range(1,m) if gcd(i,m)==a]
                                           if a else [m]) for a in ends]):
                if (seq[-2]+sum(children))%m:
                    continue
                if m==3 and children[0]>children[1]:
                    continue
                yield seq,children


def build(row,piece,shape,reps=0,bridge=0):
    p,q,h,m,H,A,B=row
    seq,children=shape
    if reps:
        i=seq.index(1)
        seq=seq[:i]+(1,)*reps+seq[i:]
    G=Graph()
    G.vertex("M",None,seq[0],1+(p+q)*seq[0])
    for i,r in enumerate(seq[1:],1):
        G.vertex("L",None,r,None,i-1)
    fork=len(seq)-1
    for b in children:
        j=fork
        if b==seq[-1]:
            for i in range(bridge+1):
                j=G.vertex("B",None,2,None,j)
            G.vertex("T",None,1,None,j)
            G.vertex("T",None,1,None,j)
        else:
            for a in chain(seq[-1],b):
                j=G.vertex("T",None,a,None,j)
    G.u=len(G.sq)
    G.parent=[-1]+[min(G.adj[i]) for i in range(1,G.u)]
    G.child=[tuple(sorted(j for j in G.adj[i] if j>i)) for i in range(G.u)]
    G.main(p,q,0,piece)
    if G.sq[0].denominator!=1:
        return None
    G.sq[0]=int(G.sq[0])
    G.n=len(G.sq)
    G.mass=list(map(int,G.mu[:G.u]))
    for i in range(1,G.u):
        e,r=divmod(sum(G.mass[j] for j in G.adj[i]),G.mass[i])
        assert not r and e>=1 and (e>=2 or len(G.adj[i])>=3)
        G.sq[i]=-e
    G.K=[-2-x for x in G.sq]
    G.base=[(c if c is not None else 1+(p+q)*a) for a,c in zip(G.mu,G.poles)]
    G.euler=[a*(len(G.adj[i])-2) for i,a in enumerate(G.mass)]
    G.adjK=[a*k for a,k in zip(G.mass,G.K)]
    for i in reversed(range(1,G.u)):
        j=G.parent[i]
        G.euler[j]+=G.euler[i]
        G.adjK[j]+=G.adjK[i]
        assert G.adjK[i]==G.euler[i]+G.mass[j]-G.mass[i]
    assert G.euler[1] in (0,1) and h==piece[2][0]*piece[2][2]+G.euler[1]
    base=10-G.n+sum(c*k for c,k in zip(G.base,G.K))
    for i in range(1,G.u):
        j=G.parent[i]
        bound=max(1,-G.euler[i]) if G.adjK[i]>=0 else h-G.euler[i]
        base-=Q(G.adjK[i]*bound,G.mass[i]*G.mass[j])
    G.ceiling=base+Q(h*(p+q+3),2)
    return G


def inventory(row,piece):
    for shape in skeletons(piece[2][0]):
        base=build(row,piece,shape)
        if base is None:
            continue
        ceiling=floor(base.ceiling)
        repeats=1 in shape[0]
        pair=shape[1]==(1,2) and shape[0][-1]==2
        for r in range((ceiling-1)//2+1 if repeats else 1):
            for j in range(ceiling-2*r if pair else 1):
                G=build(row,piece,shape,r,j)
                assert G is not None and G.ceiling==base.ceiling-2*r-j
                assert G.ceiling>=1
                yield shape,r,j,G


def project(row,G):
    p,q,h,m,*_=row
    w=[x*k for x,k in zip(G.mu,G.K)]
    val=Q(0)
    det=Q(m,p*q)/(G.mu[0]**2)
    for j in reversed(range(1,G.n)):
        i=min(G.adj[j])
        w[i]+=w[j]
        val-=w[j]**2/(G.mu[i]*G.mu[j])
        det*=G.mu[i]/G.mu[j]
    val+=w[0]**2*Q(p*q,m)
    assert det.denominator==1
    G.proj=val
    G.det=(-1)**(G.n-1)*int(det)
    G.maxrank=m-2
    G.minrank=max(1,11-G.n-ceil(val))


def deduce(row,G):
    """Finite ranks satisfying the canonical determinant condition."""
    from lattice17 import is_even_det
    project(row,G)
    return tuple(b for b in range(G.minrank,G.maxrank+1)
                 if is_even_det(abs(G.det)*(G.proj-10+G.n+b),b-1))


def loads(row,G,minimum):
    """Integer knapsack on the rooted tree. Return all solutions reaching minimum."""
    p,q,h,m,*_=row
    D=lcm(*range(1,m-2))
    tiny=None
    start=D*(10-G.n+sum(a*k for a,k in zip(G.poles[G.u:],G.K[G.u:])))
    initial=minimum*D-start
    size=G.mass
    opts={}
    def rec(i,w,r):
        # r is the exponent at i. w includes the local contribution.
        key=(i,w,r)
        if key in opts:
            return opts[key][0]
        c=1+(p+q)*size[i]-r
        children=G.child[i]
        items=[]
        def split(pos,rem,extra,sub):
            if pos==len(children):
                a,x=divmod(rem,size[i])
                if x:
                    return
                z=D*G.K[i]*c
                if a:
                    d=2 if c>=2 else min(m-3,a+1)
                    z+=2*D*a+((c-2)*D*a//d)
                    assert not D%d
                items.append((z+extra,z,a,c,sub))
                return
            j=children[pos]
            for v in range(max(0,1+G.euler[j]),rem+1):
                s,l=divmod(size[j]*r+v-G.euler[j],size[i])
                if l:
                    continue
                top=rec(j,v,s)
                if top!=tiny:
                    split(pos+1,rem-v,extra+top,sub+((j,v,s),))
        split(0,w,0,())
        best=max((x[0] for x in items),default=tiny)
        opts[key]=best,items
        return best

    def emit(key,cut):
        for upper,local,a,c,sub in opts[key][1]:
            if upper<cut:
                continue
            def parts(pos,z,vals,poles,remaining):
                if pos==len(sub):
                    yield z,vals,poles
                    return
                nxt=sub[pos]
                slack=remaining-opts[nxt][0]
                for value,vec,pvec in emit(nxt,cut-z-slack):
                    yield from parts(pos+1,z+value,vals+vec,poles+pvec,slack)
            yield from parts(0,local,(a,),(c,),upper-local)
    if rec(0,h,0) is None or rec(0,h,0)<initial:
        return
    for score,J,c in emit((0,h,0),initial):
        if J[0] and not J[1]:
            continue
        poles=c+tuple(G.poles[G.u:])
        I=J+(0,)*(G.n-G.u)
        assert sum(x*y for x,y in zip(J,size))==h
        assert G.mul(poles)==[u-v for u,v in zip(I,G.K)]
        yield I,poles,(score+start)//D


def reconstruct(row,G,small):
    I=[0]*G.n
    for u,z in small:
        I[u]=z
    W=[x*y for x,y in zip(I,G.mass)]
    for j in reversed(range(1,G.u)):
        W[G.parent[j]]+=W[j]
    assert W[0]==row[2]
    poles=list(map(int,G.base))
    r=[0]*G.u
    for j in range(1,G.u):
        i=G.parent[j]
        num=G.mass[j]*r[i]+W[j]-G.euler[j]
        r[j],rem=divmod(num,G.mass[i])
        assert not rem and W[j]>G.euler[j]
        poles[j]-=r[j]
    assert G.mul(poles)==[v-w for v,w in zip(I,G.K)]
    bnd=10-G.n+sum(k*c for k,c in zip(G.K,poles))
    for i,t in small:
        bnd+=t*(2+Q(poles[i]-2,(2 if poles[i]>=2 else min(t+1,row[3]-3))))
    return tuple(I),tuple(poles),floor(bnd)


def tables():
    from ast import literal_eval
    from pathlib import Path
    byrow={l:(r,p) for l,r,p in one()}
    lines=Path(__file__).with_suffix('.rows').read_text().splitlines()
    for idx,line in enumerate(lines,1):
        lab,shape,r,j,items=literal_eval(line)
        row,piece=byrow[lab]
        G=build(row,piece,shape,r,j)
        ranks=deduce(row,G)
        yield idx,lab,row,G,ranks,items


def inspect():
    from pathlib import Path
    import sys
    lines=[]
    for label,row,piece in one():
        stats=Counter()
        for shape,r,j,G in inventory(row,piece):
            stats['graph']+=1
            ranks=deduce(row,G)
            if not ranks:
                continue
            stats['rank']+=1
            items=[]
            for I,c,top in loads(row,G,ranks[0]):
                small=tuple((i,v) for i,v in enumerate(I) if v)
                assert (I,c,top)==reconstruct(row,G,small)
                items.append(small)
                stats['loads']+=1
                stats['allpos']+=int(min(c)>=2)
            if items:
                stats['graphs_kept']+=1
                assert len(items)==len(set(items))
                lines.append(repr((label,shape,r,j,tuple(items))))
        print(label,sorted(stats.items()))
    output=('\n'.join(lines)+'\n').encode('ascii')
    path=Path(__file__).with_suffix('.rows')
    if '--generate' in sys.argv:
        path.write_bytes(output)
    else:
        assert output==path.read_bytes()


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    inspect()
