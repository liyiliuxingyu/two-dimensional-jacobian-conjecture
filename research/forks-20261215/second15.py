"""G207d–e. Secondary contacts and large slopes. Geometry is an input."""
from collections import Counter
from itertools import combinations
from fractions import Fraction as Q
import grid15


def residue(x):
    s,Z,de,r=x
    l=Z[1]
    g=l//2
    assert r==g
    twice=2*de-(l-1)*(g-1)-(g-1)
    assert twice>=0 and twice%2==0
    return g,twice


def possible(lst):
    minimum=min(Q(r,Z[1]) for s,Z,de,r in lst)
    if minimum>Q(1,2):
        # These profiles have one distinguished high-contact axis.
        if len(lst)==1:
            assert [(Z[1],r,s) for s,Z,de,r in lst]==[(4,3,2)]
        else:
            assert all(len(Z)==9 for s,Z,de,r in lst)
            special=[(Z[1],r) for s,Z,de,r in lst if Z[1]>1]
            assert special in ([(4,3)],[(6,4)])
        return 'coefficient'
    if minimum<Q(1,2):
        assert len(lst)==1 and lst[0][1][1]==8
        return 'retain'
    for x in lst:
        g,d=residue(x)
        if g in (2,3):
            assert d%(g-1)==0
            if (1+d//(g-1))%g==0:
                return 'characteristic'
    for a,b in combinations(lst,2):
        if a[1][1]>b[1][1]:
            a,b=b,a
        g,d=residue(a)
        h,e=residue(b)
        I=grid15.dot(a[1],b[1])-2*g*h
        if g==1 and h in (2,3):
            k=1+e//(h-1)
            if I>k or (I<k and I%h):
                return 'contact'
        if (g,h)==(2,2):
            u=min(1+d,1+e)
            if I<2*u and I%4:
                return 'contact'
    return 'retain'


def screen(rank):
    records=grid15.axes(rank,raw=True)
    out=Counter()
    keys=Counter()
    for lst,V in sorted(records):
        reason=possible(lst)
        out[reason]+=1
        if reason=='retain':
            key=tuple(sorted((s,Z[1],Z[0],de,r) for s,Z,de,r in lst))
            keys[key]+=1
    print("rank",rank,"by test",sorted(out.items()))
    for key,count in sorted(keys.items()):
        print("retained profile",key,count)
    return sum(keys.values()),len(keys)


if __name__=="__main__":
    assert screen(3)==(6,4) and screen(4)==(11,5)
