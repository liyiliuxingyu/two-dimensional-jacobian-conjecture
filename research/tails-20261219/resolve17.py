"""Simultaneous numerical embedded resolutions of all true axes (G228)."""
from ast import literal_eval
from collections import Counter
from itertools import product
from pathlib import Path
from axes17 import arm, quotient, branches, survivors, ranks


def records():
    rows=iter(Path(__file__).with_name('axes17.rows').read_text().splitlines())
    for label,row,rec,G,top in survivors():
        for b,_,why in ranks(G,top):
            if why=='next':
                lab,rank,items=literal_eval(next(rows))
                assert label==lab and rank==b
                yield label,row,G,b,items
    assert not list(rows)


def sequence(v,steps):
    seq=[]
    k=0
    for r in steps:
        a,b=v,r-k
        assert b>0 and b%a
        while a!=b:
            seq.append(min(a,b))
            if a>b:
                a-=b
            else:
                b-=a
        seq.append(a)
        v=a
        k=r
    assert v==1
    return tuple(seq)


class Res:
    def __init__(self,G,tags,data):
        self.sq=G.sq.copy()
        self.c=G.poles.copy()
        self.adj=[set(x) for x in G.adj]
        self.centers=[]
        self.d=[self.new(item[1],-s) for (s,v,l),item in zip(tags,data)]
        for node,(s,v,l) in zip(self.d,tags):
            for k,x,y in arm(l,(-s-1)%l):
                a=(s+1)*x+y-1
                assert a==int(a)>0
                node=self.new(-k,-int(a),(node,))

    def link(self,i,j):
        assert i!=j and j not in self.adj[i]
        self.adj[i].add(j)
        self.adj[j].add(i)

    def new(self,sq,c,nb=()):
        idx=len(self.sq)
        self.sq.append(sq)
        self.c.append(c)
        self.adj.append(set())
        for i in nb:
            self.link(i,idx)
        return idx

    def verify(self):
        n=len(self.sq)
        assert sum(map(len,self.adj))==2*(n-1)
        assert all((self.c[i]-1)*self.sq[i]+sum(self.c[j] for j in nn)==2
                   for i,nn in enumerate(self.adj))

    def reduce(self):
        """Only SNC-preserving blowdowns. Index gaps mark contracted curves."""
        order=[]
        while True:
            i=next((i for i,a in enumerate(self.sq)
                    if a==-1 and 1<=len(self.adj[i])<=2),None)
            if i is None:
                return tuple(order)
            order.append(i)
            nb=sorted(self.adj[i])
            for v in nb:
                self.sq[v]+=1
                self.adj[v].remove(i)
            self.adj[i].clear()
            self.sq[i]=None
            if len(nb)==2:
                self.link(*nb)

    def classify(self,bx):
        keep=[i for i,v in enumerate(self.sq) if v is not None]
        if max(self.sq[i] for i in keep)<0:
            if min(self.c[i] for i in keep)<=0:
                return 'zero'
            if bx==0:
                return 'torsion'
        return 'next'


def resolve(G,tags,data,A,choice):
    R=Res(G,tags,data)
    n=len(tags)
    bseq=[sequence(t[1],prof) for t,prof in zip(tags,choice)]
    assert all(sum(x*(x-1) for x in seq)==2*datum[2] for seq,datum in zip(bseq,data))
    I=list(map(list,A))
    num=[0]*n
    groups=[{i:{G.root:v} for i,(s,v,l) in enumerate(tags)}]
    while groups:
        loc=groups.pop()
        idx=tuple(sorted(loc))
        through=tuple(sorted(loc[idx[0]]))
        assert len(through) in (1,2)
        assert all(tuple(sorted(p))==through for p in loc.values())
        if len(idx)==len(through)==1 and loc[idx[0]][through[0]]==1:
            i=idx[0]
            if num[i]<len(bseq[i]):
                return None
            R.link(through[0],R.d[i])
            continue
        mult={i:(bseq[i][num[i]] if num[i]<len(bseq[i]) else 1) for i in idx}
        for i in idx:
            num[i]+=1
            a=min(loc[i].values())
            if mult[i]>a or len(through)==2 and mult[i]!=a:
                return None
            R.sq[R.d[i]]-=mult[i]**2
        pole=sum(R.c[k] for k in through)-1-sum(tags[i][0]*mult[i] for i in idx)
        z=R.new(-1,pole,through)
        R.centers.append((through,tuple(mult.items()),z))
        for k in through:
            R.sq[k]-=1
        if len(through)==2:
            k,h=through
            R.adj[k].remove(h)
            R.adj[h].remove(k)
        new={}
        for i in idx:
            new[i]={k:r-mult[i] for k,r in loc[i].items() if r>mult[i]}
            new[i][z]=mult[i]
        for i in idx:
            for j in idx:
                if i<j:
                    a=I[i][j]-mult[i]*mult[j]
                    if a<0:
                        return None
                    I[i][j]=I[j][i]=a
                    common=(set(new[i])&set(new[j]))-{z}
                    if (a and new[i].keys()!=new[j].keys()) or (not a and common):
                        return None
        while new:
            first=min(new)
            cl={i for i in new if i==first or I[first][i]}
            if any(bool(I[i][j])!=(j in cl) for i in cl for j in new if i!=j):
                return None
            groups.append({i:new.pop(i) for i in sorted(cl)})
    assert not any(map(any,I))
    R.verify()
    return R


def check_cases(label,row,G,b,items):
    for index,(tags,data,A) in enumerate(items):
        bx=b-sum(1+quotient(s,l)[0] for s,v,l in tags)
        assert bx>=0
        for choice in product(*(branches(v,datum[2]) for (s,v,l),datum in zip(tags,data))):
            R=resolve(G,tags,data,A,choice)
            if R is None:
                yield index,choice,bx,None,(),'contacts'
                continue
            order=R.reduce()
            yield index,choice,bx,R,order,R.classify(bx)


def inspect():
    total=Counter()
    kept=Counter()
    for args in records():
        label,row,G,b,items=args
        counts=Counter()
        for index,choice,bx,R,order,why in check_cases(*args):
            counts[why]+=1
            if why=='next':
                kept[label]+=1
        print(label,b,len(items),sorted(counts.items()))
        total.update(counts)
    print('all',sorted(total.items()))
    print('retained',sorted(kept.items()))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    inspect()
