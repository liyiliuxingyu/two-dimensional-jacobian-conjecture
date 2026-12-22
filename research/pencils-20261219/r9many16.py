"""G213c. Exact enumeration for row 9. Run alongside r29extra16.py."""
from functools import lru_cache
from itertools import combinations, product
from math import gcd
from fractions import Fraction as F

from r29extra16 import cases


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def axis_lists(b):
    types = [(s,l) for s in range(1,8-b)
             for l in range(1,8) if s*l<=7]
    from itertools import combinations_with_replacement
    for r in range(2,b+1):
        for seq in combinations_with_replacement(types,r):
            if sum(s*l for s,l in seq)==7 and sum(s for s,l in seq)<=7-b:
                yield tuple(sorted(seq,key=lambda sl:(sl[1],-sl[0])))


@lru_cache(None)
def chars(l,delta):
    if delta<0:return ()
    out=[]
    def walk(d,low,left,terms):
        if d==1:
            if not left:out.append(terms)
            return
        for n in range(low,left+1):
            d1=gcd(d,n)
            if d1<d and n*(d-d1)<=left:
                walk(d1,n+1,left-n*(d-d1),terms+((n,d-d1),))
    walk(l,1,2*delta+l-1,())
    return tuple(out)


def values(l,terms):
    return tuple((F(n,l),cnt) for n,cnt in terms)


def first_contact(l,m,terms,I):
    # Fix one root of the l-branch and the closest of the m conjugates.
    remaining=F(I,l)
    for z,cnt in values(m,terms):
        if remaining<=z*m:return remaining/m
        remaining-=z*cnt
        m-=cnt
    return remaining/m


@lru_cache(None)
def pair(l,m,I,a,b):
    if I<=0:return None
    h=first_contact(l,m,b,I)
    if first_contact(m,l,a,I)!=h:return None
    if h<min(F(1,l),F(1,m)):return None
    if l%h.denominator and m%h.denominator:return None
    return h


def checks(data):
    for types in product(*(chars(l,delta) for s,l,w,delta in data)):
        hs=[]
        for i,j in combinations(range(len(data)),2):
            s,l,x,d=data[i]
            t,m,y,e=data[j]
            I=6*l*m-dot(x,y)
            h=pair(l,m,I,types[i],types[j])
            if h is None:break
            hs.append(h)
        else:
            yield types,tuple(hs)


def vectors(l,s,u,v,j,k,tot):
    n=len(u)
    maxsum=1+3*l*(l-1)
    def walk(i,a,c,q,vals):
        if a<0 or c<0 or q<0:return
        if i==n:
            if a==c==0 and vals[j]==vals[k] and chars(l,q):
                yield vals,q
            return
        h=min(tot[i]//s,2*l)
        if i==k and j<i:choices=(vals[j],)
        elif i==j and k<i:choices=(vals[k],)
        else:choices=range(h+1)
        for x in choices:
            if x<=h:
                yield from walk(i+1,a-x*u[i],c-x*v[i],q-x*(x-1)//2,vals+(x,))
    yield from walk(0,6*l,6*l,maxsum,())


def config(case,axis):
    b,cols,start,end=case
    j,k=cols.index(start),cols.index(end)
    u,v=zip(*((int(x[0]),int(x[1])) for x in cols))
    J=tuple(3*a+4*c-1-2*(i==j)+2*(i==k) for i,(a,c) in enumerate(zip(u,v)))
    eroots=[]
    for i,h in combinations(range(len(cols)),2):
        if cols[i]==cols[h] and {i,h}.isdisjoint([j,k]):
            eroots.append((i,h))
    def walk(seq,tot,data,exc):
        s,l=seq[0]
        if len(seq)==1:
            if any(z%s or z>2*l*s for z in tot):return
            w=tuple(z//s for z in tot)
            if dot(w,u)!=6*l or dot(w,v)!=6*l or w[j]!=w[k]:return
            d=1+3*l*(l-1)-sum(z*(z-1)//2 for z in w)
            opts=((w,d),)
        else:opts=vectors(l,s,u,v,j,k,tot)
        for w,d in opts:
            if any(w[f]-w[g]!=(idx==len(data)) for f,g,idx in exc):continue
            new=data+((s,l,w,d),)
            if seq[1:]:
                yield from walk(seq[1:],tuple(a-s*z for a,z in zip(tot,w)),new,exc)
            else:
                for terms,hs in checks(new):
                    yield new,exc,terms,hs
    for count in range(b-len(axis)+1):
        for pairs in combinations(eroots,count):
            if len({i for pair in pairs for i in pair})!=2*count:continue
            for idxs in product([i for i,(s,l) in enumerate(axis) if s==2],repeat=count):
                exc=tuple((f,g,i) for (f,g),i in zip(pairs,idxs))
                tot=list(J)
                for f,g,i in exc:
                    tot[f]+=1
                    tot[g]-=1
                yield from walk(axis,tuple(tot),(),exc)


if __name__=='__main__':
    all_rows=[]
    for case in sorted(cases()):
        print(case)
        for axis in axis_lists(case[0]):
            got=list(config(case,axis))
            for row in got:
                all_rows.append((case[0],row))
                print(axis,row)
    assert all_rows == [(5, (((1,1,(0,0,0,0,0,1,1,2),0),
                              (1,6,(1,1,3,2,2,5,5,11),11)),
                             (), ((), ((4,4),(11,1))), (F(2,3),)))]
    print("single-axis delta", [(b,chars(7,19-b)) for b in (3,4,5)])
    assert (chars(7,16),chars(7,15),chars(7,14)) == ((),(((6,6),),),())
