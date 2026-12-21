"""Finite verification of the cyclic gluing in G472--473. No existence test."""
from math import gcd
from itertools import product
from collections import Counter
from fractions import Fraction

def orbits(n, steps):
    # Generate the equivalence relation by lifting loops and gluing across
    # circles. Inverse translations are powers of the forward translations.
    seen=set()
    ans=[]
    for a in range(n):
        if a in seen:
            continue
        part=[a]
        seen.add(a)
        for b in part:
            for s in steps:
                c=(b+s)%n
                if c not in seen:
                    seen.add(c)
                    part.append(c)
        ans.append(part)
    return ans

def gluing(p,B,high,low,outer,b):
    # low = [(A_c, (L_i))]; outer = tuple of L_i. Impose the necessary
    # weighted count through divisibility, not existence of a Keller pair.
    delta=sum(high)+sum(A for A,_ in low)
    assert B%gcd(*outer)==0 and all(A%gcd(*li)==0 for A,li in low)
    local=[gcd(delta,*outer)]+[gcd(B-A,*li) for A,li in low]
    beta=gcd(B,*high,*outer,*(v for _,li in low for v in li))
    assert beta%b==0 and all(t%beta==0 for t in local)
    n=p*B
    steps=[p*delta]+[-p*d for d in high]+[-p*A for A,_ in low]
    assert sum(steps)==0
    for t in local:
        steps.append(p*t)
    comps=orbits(n,steps)
    assert len(comps)==p*beta
    boundary=[[] for _ in comps]
    ids={}
    for k,part in enumerate(comps):
        assert sorted(part)==list(range(k,n,len(comps)))
        assert len(set(i%(p*b) for i in part))==1
        for i in part:
            ids[i]=k
    assert set(Counter(k%(p*b) for k in range(len(comps))).values())=={beta//b}
    for j,d in enumerate(high):
        F=gcd(B,d)
        cycles=orbits(n,[-p*d])
        assert len(cycles)==p*F
        for cyc in cycles:
            assert len(cyc)==B//F
            k=ids[cyc[0]]
            assert all(ids[x]==k for x in cyc)
            winding=Fraction(len(cyc)*d,B)
            assert winding.denominator==1 and winding==d//F
            boundary[k].append((j,int(winding)))
    for part in boundary:
        assert sum(v for _,v in part)==sum(high)//beta
        assert Counter(j for j,_ in part)==Counter(
            {j:gcd(B,d)//beta for j,d in enumerate(high)})
    return beta,tuple(local),tuple(boundary[0])

if __name__=="__main__":
    counts=Counter()
    examples=[
        (5,12,(6,9),((6,(3,)),),(6,),3),
        (3,12,(6,8),((8,(4,)),(6,(2,4))),(4,),2),
        (3,8,(12,),(),(8,),4),
        (5,15,(9,12,6),((6,(3,)),),(3,6),3)]
    for e in examples:
        print(e,gluing(*e))
    for B in range(2,16):
        divisors=[k for k in range(1,B+1) if B%k==0]
        for A in range(1,B):
            for B0 in divisors:
                for H in product(range(1,10),repeat=2):
                    for p in (3,5):
                        li=(gcd(A,2),) if A>1 else (1,)
                        beta,_,_=gluing(p,B,H,[(A,li)],(B0,),1)
                        counts["two holes with low"]+=1
                        counts["split"]+=int(beta>1)
        for H in product(range(1,7),repeat=3):
            for p in (3,5):
                b=gcd(B,*H)
                beta,_,_=gluing(p,B,H,[],(B,),b)
                assert beta==b
                counts["three holes"]+=1
    assert counts['split']>0
    print(sorted(counts.items()))
    print("All cyclic components, degrees and individual boundary windings agree.")
