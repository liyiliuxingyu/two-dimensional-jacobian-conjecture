"""G207. Enumerate row 16 in the three-section model.
A class is (U-degree, t-degree, multiplicities in total-transform basis).
The order 999 denotes the constant section U=P, hence infinite order.
The test is a filter only. The geometry is assumed, not proved here.
"""
from math import gcd
from fractions import Fraction as Q
from collections import Counter
from itertools import product


def dot(x,y):
    return x[0]*y[1]+x[1]*y[0]-sum(a*b for a,b in zip(x[2:],y[2:]))


def K(x):
    return sum(x[2:])-2*(x[0]+x[1])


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
    if sum(s for s,*_ in lst)>9-rank:
        return False
    if not any(R):
        return True
    if dot(R,R)>=0 or K(R)<0 or R[0]<0:
        return False
    terms=[]
    for s,Z,*_ in lst:
        terms.append([(c,k) for c,d,k in finite(s,lim) if d==dot(R,Z)])
    return any(sum(c for c,k in picks)<=lim and sum(k for c,k in picks)==K(R)
               for picks in product(*terms))


def projected(lst):
    # Gram of classes after eliminating the boundary (B* squared = 5/3).
    from sympy import Matrix
    A=Matrix([[3*x[1]*y[1]-5*dot(x,y) for _,y,*_ in lst] for _,x,*_ in lst])
    return all(A[:j,:j].det()>0 for j in range(1,len(lst)+1))


def axes(rank,raw=False):
    assert rank in (3,4)
    J={3:(6,8,4,2,4,2,3,3),4:(4,8,2,2,2,2,1,3,1)}[rank]
    assert dot(J,J)==41-rank and K(J)==-7-rank

    def possibilities(l):
        for q in range(min(J[0],2*l)+1):
            if not q and l!=1:
                continue
            for u in product(range(max(0,q-l),min(l,q)+1),repeat=3):
                V=tuple(i for a in u for i in (a,q-a))
                if rank==3 and V[0]+V[2]!=l:
                    continue
                Z=(q,l)+V+((V[4],) if rank==4 else ())
                delta=1+(dot(Z,Z)+K(Z))//2
                if delta<0:
                    continue
                for r in (range(1,q+1) if q else [999]):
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
        if len(lst)>=rank:
            return
        for l in range(last,mass+1):
            for Z,de,r in types[l-1]:
                q=Z[0]
                if q>R[0] or (q==0 and any(A[0]==0 for ss,A,dd,rr in lst)):
                    continue
                slope=Q(r,l)

                def clash(A,rr):
                    m=A[1]
                    if slope!=Q(rr,m):
                        return min(slope,Q(rr,m))<=Q(1,2) or dot(A,Z)!=min(m*r,l*rr)
                    extra=gcd(l,m)//slope.denominator if slope<=Q(1,2) else 0
                    return dot(A,Z)<m*r+extra

                if any(clash(A,rr) for ss,A,dd,rr in lst):
                    continue
                for s in range(1,min(5,mass//l)+1):
                    if s*q>R[0]:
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
        key=tuple(sorted((s,Z[1],Z[0],de,r) for s,Z,de,r in lst))
        print('classes',lst,'V',R)
        counts[key]+=1
    print('total',len(records),'profiles',len(counts))
    for key,count in sorted(counts.items()):
        print(key,count)
    return len(records),len(counts)


if __name__=="__main__":
    assert axes(3)==(15,9) and axes(4)==(34,11)
