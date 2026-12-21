"""Recheck G231 via independent leg subsets and integer adjugate products."""
from itertools import combinations, product
from collections import Counter
from math import gcd, lcm, isqrt
from pathlib import Path
from ast import literal_eval
from sympy import ZZ
from sympy.polys.matrices import DomainMatrix
from graph17 import Q
from tree17 import one, build


def subsets(start,end):
    seq=range(start+1,end)
    for i in range(len(seq)+1):
        yield from combinations(seq,i)


def skeleton(t):
    # An internal leg has one minimum after removing repetitions.
    for m in (2,3,4,6):
        for low in range(1,min(t,m)+1):
            for left,right in product(subsets(low,t),subsets(low,m)):
                chain=((t,)+left[::-1] if t!=low else ())+ (low,) + (right+(m,) if m!=low else ())
                if len(chain)==1 or gcd(*chain[:2])!=1:
                    continue
                if any((a+c)%b for a,b,c in zip(chain,chain[1:],chain[2:])):
                    continue
                for length in (2,3):
                    for children in product(range(1,m+1),repeat=length):
                        if (chain[-2]+sum(children))%m:
                            continue
                        if any(x==m for x in children) and m!=2:
                            continue
                        ends=tuple(gcd(m,x) if x!=m else 0 for x in children)
                        if sum(m-x for x in ends)!=m+1:
                            continue
                        if tuple(sorted(zip(ends,children),key=lambda z:(z[0] or m,z[1])))!=tuple(zip(ends,children)):
                            continue
                        yield chain,children


def inventory(row,piece):
    first=set()
    for shape in skeleton(piece[2][0]):
        if shape in first:
            continue
        first.add(shape)
        G=build(row,piece,shape)
        if not G:
            continue
        d=int(G.ceiling//1)
        for a,b in product(range(d+1) if 1 in shape[0] else (0,),
                           range(d+1) if 2 in shape[1] and shape[0][-1]==2 else (0,)):
            if 2*a+b>=d:
                continue
            yield shape,a,b,build(row,piece,shape,a,b)


def inverse(G):
    n=G.n
    arr=[[a if i==j else int(j in G.adj[i]) for j in range(n)] for i,a in enumerate(G.sq)]
    M=DomainMatrix.from_list(arr,ZZ)
    d=int(M.det())
    assert (-1)**(n-1)*d>0
    adj,div=M.inv_den()
    assert d%div==0
    return abs(d),[[int(x*(abs(d)//div)) for x in row] for row in adj.to_list()]


def ranks(row,G,d,K):
    # K = d * projection
    for b in range(1,row[3]-1):
        A=K-(10-G.n-b)*d
        if A<=0:
            continue
        if b==1:
            if isqrt(A)**2==A:
                yield b
        elif b%2==0:
            if A%2==0:
                yield b
        elif A%4==0 or (A-(-1)**(b//2))%4==0:
            yield b


def stats(G,row,counts):
    p,q,h,m,*_=row
    d,M=inverse(G)
    k=[-x-2 for x in G.sq]
    v=[sum(x*y for x,y in zip(a,k)) for a in M]
    K=sum(x*y for x,y in zip(v,k))
    choices=list(ranks(row,G,d,K))
    if not choices:
        return set()
    counts['rank']+=1
    size=G.mass
    parts=[1]+[0]*h
    for u in size:
        for j in range(u,h+1):
            parts[j]+=parts[j-u]
    counts['raw']+=parts[h]
    # Linear upper bound for all extensions of a partial vector.
    # At each child height increases by at least 1/(parent * child).
    ht=[Q(0)]
    for i in range(1,G.u):
        j=G.parent[i]
        ht.append(ht[j]+Q(1,size[i]*size[j]))
    den=lcm(*range(2,m-2))
    upper=[]
    for i,r in enumerate(size):
        cap=1+(p+q)*r-int(-(-ht[i]*r//1))
        upper.append([a*(den*(v[i]+2*d)+(cap-2)*d*den//(2 if cap>=2 else min(a+1,m-3)))
                      for a in range(1+h//r)])
    # Fix high indices first, then use the exact maximum of the linear relaxation
    # on all lower indices with the remaining mass.
    inf=None
    best=[[0]+[inf]*h]
    for i,r in enumerate(size):
        nxt=[]
        for w in range(h+1):
            vals=[upper[i][a]+best[-1][w-r*a] for a in range(w//r+1)
                  if best[-1][w-r*a] is not inf]
            nxt.append(max(vals,default=inf))
        best.append(nxt)
    need=den*((min(choices)-10+G.n)*d+K)
    work=[]
    found=set()

    def visit(i,w,left):
        if best[i][w] is inf or best[i][w]<left:
            return
        if w:
            j=i-1
            for t in range(w//size[j]+1):
                if t:
                    work.append((j,t))
                visit(j,w-size[j]*t,left-upper[j][t])
                if t:
                    work.pop()
            return
        counts['linear']+=1
        if work[-1][0]==0 and (len(work)==1 or work[-2][0]!=1):
            return
        z=0
        for j,t in work:
            c0=-v[j]+sum(a*M[j][u] for u,a in work)
            if c0%d:
                return
            a=2 if c0>=2*d else min(t+1,m-3)
            z+=t*(den*(v[j]+2*d)+(c0-2*d)*den//a)
        if z<need:
            return
        C=[-x for x in v]
        for j,t in work:
            C=[x+t*y for x,y in zip(C,M[j])]
        if any(x%d for x in C) or C[0]!=(1+(p+q)*size[0])*d:
            return
        for i in range(1,G.u):
            j=G.parent[i]
            if (C[i]-d)*size[j]>=(C[j]-d)*size[i]:
                return
        found.add(tuple(reversed(work)))
    visit(G.u,h,need)
    return found


def inspect():
    import tree17
    lines=Path(__file__).with_name('tree17.rows').read_text().splitlines()
    saved={}
    for line in lines:
        lab,shape,x,y,rows=literal_eval(line)
        key=lab,shape,x,y
        assert key not in saved and len(set(rows))==len(rows)
        saved[key]=set(rows)
    total=Counter()
    for lab,row,piece in one():
        counts=Counter()
        seen=set()
        assert set(skeleton(piece[2][0]))==set(tree17.skeletons(piece[2][0]))
        for shape,x,y,G in inventory(row,piece):
            counts['graph']+=1
            seen.add((shape,x,y))
            found=stats(G,row,counts)
            exp=saved.pop((lab,shape,x,y),set())
            assert found==exp,(lab,shape,x,y,len(found),len(exp))
            if found:
                counts['kept']+=1
                counts['loads']+=len(found)
        assert seen=={(sh,x,y) for sh,x,y,_ in tree17.inventory(row,piece)}
        total+=counts
        print(lab,sorted(counts.items()))
    assert not saved
    print('all',sorted(total.items()))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    inspect()
