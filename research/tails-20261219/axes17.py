"""Axis, finite-chain and intersection enumeration, G228. All arithmetic exact."""
from collections import Counter
from functools import cache
from math import ceil, gcd, prod
from fractions import Fraction as Q
from graph17 import arm
from lattice17 import ranks, survivors, is_even_det


@cache
def quotient(s,order):
    if order==1:
        return 0,0,0,Q(0),s
    rays=arm(order,(-s-1)%order)
    a=[int((s+1)*x+y-1) for k,x,y in rays]
    assert all((s+1)*x+y==d+1 and d>0 for d,(k,x,y) in zip(a,rays))
    length=len(a)
    K=sum((k-2)*d for d,(k,x,y) in zip(a,rays))
    charge=s-length+(length if order==s else 1)
    return length,a[0],K,rays[0][1],charge


@cache
def branches(v,delta):
    """Characteristic numerator lists. Include no removable integral terms."""
    def step(g,k,amount):
        if g==1:
            if amount==0:
                yield ()
            return
        for t in range(k+1,1+amount//(g-1)):
            h=gcd(g,t)
            if h<g:
                for rest in step(h,t,amount-t*(g-h)):
                    yield (t,)+rest
    return tuple(step(v,0,2*delta+v-1))


@cache
def types(h,b,cost,m,start=(1,1,1)):
    """Sorted lists of (axis weight, contact, quotient order)."""
    if not h:
        return ((),)
    if b<1 or cost<1:
        return ()
    out=[]
    for s in range(1,min(h,m-4)+1):
        for order in range(1,s+1):
            if gcd(s+1,order)>1:
                continue
            k,_,_,_,w=quotient(s,order)
            if k+1>b or w>cost:
                continue
            for v in range(1,h//s+1):
                tag=(s,v,order)
                if tag<start:
                    continue
                for rest in types(h-s*v,b-1-k,cost-w,m,tag):
                    out.append((tag,)+rest)
    return tuple(out)


def profiles(G,b,tags):
    theta=G.bound/G.H**2
    R=G.weight-b
    length,heads,ke,inv,cost=zip(*(quotient(s,l) for s,v,l in tags))
    target=R-sum(ke)
    total=sum(s for s,v,l in tags)
    slack=G.bound-R
    trans=theta*G.H
    groups=[]
    for i,(s,v,l) in enumerate(tags):
        row=[]
        low=total-s
        # (s+1)w = s(cv-2+2 delta)+T+a, with T>=low.
        for w in range(ceil(Q(s*(G.c*v-2)+low+heads[i],s+1)),1+target//s):
            bot=G.c*v-2-w
            for x in range(bot,min(ceil(theta*v*v-inv[i]),1+(w-low-heads[i])//s),2):
                delta=(x-bot)//2
                if not branches(v,delta):
                    continue
                stress=w-s*x-heads[i]
                if (not low and stress) or (low and stress<low):
                    continue
                if len(tags)>1 or sum(length):
                    extra=abs(G.det)*(slack*(theta*v*v-x)-(trans*v-w)**2)
                    if extra<=0 or not is_even_det(extra,b-2):
                        continue
                row.append((w,x,delta,stress))
        if not row:
            return
        groups.append(row)
    rest=[0]
    for (s,_,_),group in reversed(list(zip(tags,groups))):
        rest.append(rest[-1]+s*group[0][0])

    def assign(data,rem):
        i=len(data)
        if i==len(tags):
            if rem==0:
                yield data
            return
        s=tags[i][0]
        for item in groups[i]:
            if s*item[0]+rest[len(tags)-1-i]>rem:
                break
            if i and tags[i]==tags[i-1] and item<data[-1]:
                continue
            yield from assign(data+(item,),rem-s*item[0])
    yield from assign((),target)


def edges(tags,data):
    """Enumerate positive pairwise intersections via weighted row sums."""
    n=len(tags)
    ss,vs,orders=zip(*tags)
    excess=[p[3]-sum(ss)+s for s,p in zip(ss,data)]
    assert min(excess)>=0
    A=[[int(i!=j) for j in range(n)] for i in range(n)]

    def step(indices):
        if not indices:
            yield tuple(map(tuple,A))
            return
        i=min(indices,key=lambda k:(excess[k],k))
        rest=tuple(j for j in indices if j!=i)

        def around(cursor):
            if cursor==len(rest):
                if not excess[i]:
                    yield from step(rest)
                return
            j=rest[cursor]
            top=min(excess[i]//ss[j],excess[j]//ss[i])
            first=top if cursor==len(rest)-1 else 0
            for t in range(first,top+1):
                y=t+1
                tri=[sorted((y*vs[k],A[i][k]*vs[j],A[j][k]*vs[i]))
                     for k in range(n) if k not in indices]
                if any(a!=b for a,b,c in tri):
                    continue
                excess[i]-=ss[j]*t
                excess[j]-=ss[i]*t
                A[i][j]=A[j][i]=y
                yield from around(cursor+1)
                excess[i]+=ss[j]*t
                excess[j]+=ss[i]*t
                A[i][j]=A[j][i]=1
        yield from around(0)
    yield from step(tuple(range(n)))


def full_lattice(G,b,tags,data,A):
    theta=G.bound/G.H**2
    n=len(tags)
    ss,vs,orders=zip(*tags)
    chains=[quotient(s,l) for s,l in zip(ss,orders)]
    rank=b-n-sum(q[0] for q in chains)
    mat=[[theta*v*w-(A[i][j] if i!=j else data[i][1]+chains[i][3])
          for j,w in enumerate(vs)] for i,v in enumerate(vs)]
    det=abs(G.det)*prod(orders)
    for i in range(n):
        pivot=mat[i][i]
        if pivot<=0:
            return False
        det*=pivot
        for j in range(i+1,n):
            for k in range(i+1,n):
                mat[j][k]-=mat[i][k]*mat[j][i]/pivot
    return is_even_det(det,rank)


def axial(G,b,row):
    p,q,h,m,*_=row
    for t in types(G.H,b,m-1-b,m):
        n=len(t)
        if n==1 and (t[0][1]==1 or 2*(t[0][0]+1)>m):
            continue
        if all(s==1 for s,v,l in t) and m-1-b-n>q*h-n:
            continue
        for data in profiles(G,b,t):
            for A in edges(t,data):
                if full_lattice(G,b,t,data,A):
                    yield t,data,A


def everything():
    for label,row,rec,G,top in survivors():
        for b,_,why in ranks(G,top):
            if why=='next':
                yield label,row,G,b,tuple(axial(G,b,row))


def inspect():
    from pathlib import Path
    import sys
    total=Counter()
    lines=[]
    for label,row,G,b,items in everything():
        counts=Counter(len(t) for t,data,W in items)
        print(label,b,sorted(counts.items()))
        total.update(counts)
        lines.append(repr((label,b,items)))
    path=Path(__file__).with_suffix('.rows')
    output=('\n'.join(lines)+'\n').encode('ascii')
    if '--generate' in sys.argv:
        path.write_bytes(output)
    else:
        assert output==path.read_bytes()
    print('all',sorted(total.items()))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    inspect()
