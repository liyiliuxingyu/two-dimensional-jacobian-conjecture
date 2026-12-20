"""Necessary intersection tests for row 13, product model.
Class = (l, w, multiplicities on the three graphs in total-transform basis).
A non-vertical axis is allowed order 999 if y=a*x^2 identically.
"""
from math import gcd
from fractions import Fraction as Q
from collections import Counter
from itertools import product

def dot(x,y):
    return 2*(x[0]*y[0]+x[0]*y[1]+x[1]*y[0])-sum(a*b for a,b in zip(x[2:],y[2:]))


def K(x):
    return sum(x[2:])-4*x[0]-2*x[1]

def finite(s,b):
    # Each entry is (number of curves, V.D, K.V) for a single finite point.
    blocks={1:(),2:((1,1,0),),3:((2,2,0),),4:((1,2,0),(1,1,1),(3,3,0)),5:((4,4,0),)}
    yield (0,0,0)
    for c,d,k in blocks[s]:
        if c<=b:
            for cc,dd,kk in finite(s,b-c):
                yield (c+cc,d+dd,k+kk)


def verify_finite(rank,lst,R):
    lim=rank-len(lst)
    if sum(s for s,*_ in lst)>8-rank:
        return False
    if not any(R):
        return True
    if dot(R,R)>=0 or K(R)<0 or R[0]!=0 or R[1]<0:
        return False
    terms=[]
    for s,Z,*_ in lst:
        terms.append([(c,k) for c,d,k in finite(s,lim) if d==dot(R,Z)])
    return any(sum(c for c,k in picks)<=lim and sum(k for c,k in picks)==K(R)
               for picks in product(*terms))


def projected(lst):
    # Gram of classes after eliminating the boundary (B* squared = 3/2).
    from sympy import Matrix
    A=Matrix([[2*x[0]*y[0]-3*dot(x,y) for _,y,*_ in lst] for _,x,*_ in lst])
    return all(A[:j,:j].det()>0 for j in range(1,len(lst)+1))



def vectors(t,l,w):
    n=l+w
    seq=range(n+1)
    if t==0:
        for a,b,c in product(seq,repeat=3):
            yield (a,n-a,b,n-b,c,n-c)
        return
    for tri in product(seq,repeat=t):
        for pairs in product(seq,repeat=3*(2-t)):
            singles=[]
            for j in range(3):
                rem=2*n-sum(tri)-sum(pairs)+sum(pairs[j*(2-t):(j+1)*(2-t)])
                ss=[a for a in product(seq,repeat=t) if sum(a)==rem]
                if not ss:
                    break
                singles.append(ss)
            else:
                for a,b,c in product(*singles):
                    yield tri+pairs+a+b+c


def axes(rank,raw=False):
    t=rank-4
    J=(8,2)+(8,)*t+(5,)*(6-3*t)+(2,)*(3*t)
    assert dot(J,J)==46-rank and K(J)==-2-rank

    def possibilities(l):
        for w in range(3):
            for v in vectors(t,l,w):
                Z=(l,w)+v
                delta=1+(dot(Z,Z)+K(Z))//2
                if delta<0:
                    continue
                for r in [*range(1,2*(l+w)+1)]+([999] if l==1 and w==0 else []):
                    g=gcd(l,r)
                    if 2*delta<(l-1)*(r-1)+g-1:
                        continue
                    if g==1 and 2*delta!=(l-1)*(r-1):
                        continue
                    yield Z,delta,r

    types=[list(possibilities(l)) for l in range(1,9)]
    print('rank',rank,'individual candidates by l',list(map(len,types)))

    def search(mass,last,R,lst):
        if mass==0:
            if verify_finite(rank,lst,R) and projected(lst):
                yield lst,R
            return
        if len(lst)>=rank or sum(x[0] for x in lst)>=8-rank:
            return
        for l in range(last,mass+1):
            if l<mass and 1+sum(x[0] for x in lst)>=8-rank:
                continue
            for Z,de,r in types[l-1]:
                # A last simple axis with all s=1 leaves no finite exceptional part.
                if mass==l and all(x[0]==1 for x in lst) and R!=Z:
                    continue
                q=Z[1]
                if q>R[1] or (r==999 and any(rr==999 for ss,A,dd,rr in lst)):
                    continue
                slope=Q(r,l)

                def clash(A,rr):
                    m=A[0]
                    if slope!=Q(rr,m):
                        return min(slope,Q(rr,m))<=Q(1,2) or dot(A,Z)!=min(m*r,l*rr)
                    extra=gcd(l,m)//slope.denominator if slope<=Q(1,2) else 0
                    return dot(A,Z)<m*r+extra

                if any(clash(A,rr) for ss,A,dd,rr in lst):
                    continue
                for s in range(1,min(5,mass//l)+1):
                    if s+sum(x[0] for x in lst)>8-rank:
                        break
                    if s*q>R[1]:
                        break
                    if s*dot(Z,Z)>dot(J,Z):
                        continue
                    yield from search(mass-s*l,l,tuple(a-s*b for a,b in zip(R,Z)),lst+[(s,Z,de,r)])

    records=set()
    for lst,R in search(8,1,J,[]):
        records.add((tuple(sorted(lst)),R))
    if raw:
        return records
    counts=Counter()
    for lst,R in sorted(records):
        key=tuple(sorted((s,Z[0],Z[1],de,r) for s,Z,de,r in lst))
        counts[key]+=1
    print('total',len(records),'profiles',len(counts))
    for key,count in sorted(counts.items()):
        print(key,count)
    low=Counter()
    for lst,R in records:
        slope=min(Q(r,Z[0]) for _,Z,_,r in lst)
        assert slope in (Q(1,4),Q(1,2)) or slope>=Q(3,4)
        low[slope]+=1
        if slope==Q(1,4):
            if len(lst)==1:
                (s,Z,de,r),=lst
                assert (s,Z[0],de,r)==(1,8,23-rank,2)
            else:
                assert len(lst)==2 and all((s,Z[0],de,r)==(1,4,0,1) for s,Z,de,r in lst)
                assert dot(lst[0][1],lst[1][1])==24-rank
    print("minimum slope",sorted(low.items()))
    return len(records),len(counts),low[Q(1,4)],low[Q(1,2)]



if __name__=="__main__":
    for b in (4,5,6):
        assert axes(b)=={4:(551,28,13,67),5:(81,12,1,79),6:(123,17,41,68)}[b]
