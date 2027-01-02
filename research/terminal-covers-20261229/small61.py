"""The finite range in G3476 and exact labelled triples on at most ten letters."""
from collections import Counter
from itertools import permutations
from math import gcd, factorial
from sympy.combinatorics import Permutation, PermutationGroup

def candidates():
    for p in range(3,8):
        for q in range(2,p):
            if gcd(p,q)>1:
                continue
            for m in range(1,6):
                for h in range(1,p+1):
                    if p%h and q%h:
                        continue
                    if ((p+q)*m-1)%h:
                        continue
                    n,u=p*q*m//h, ((p+q)*m-1)//h
                    if n<8 or n-u<3:
                        yield p,q,m,h,n,u,n-u

def prod(a,b):
    return tuple(a[i] for i in b)

def inv(a):
    u=[0]*len(a)
    for i,k in enumerate(a):
        u[k]=i
    return tuple(u)

def profile(a):
    seen=set()
    v=[]
    for i in range(len(a)):
        if i in seen:
            continue
        size=0
        while i not in seen:
            size+=1
            seen.add(i)
            i=a[i]
        v.append(size)
    return tuple(sorted(v))

def every(lengths, letters, t):
    if not letters:
        yield tuple(t)
        return
    i=letters[0]
    for r in sorted(set(lengths)):
        rest=list(lengths)
        rest.remove(r)
        for tail in permutations(letters[1:],r-1):
            c=(i,)+tail
            for x,y in zip(c,c[1:]+c[:1]):
                t[x]=y
            yield from every(rest,tuple(z for z in letters if z not in c),t)

def centralizer(n,u):
    for j in range(u):
        for a in permutations(range(u,n)):
            g=tuple((i+j)%u for i in range(u))+a
            yield g,inv(g)

def triples(row):
    p,q,m,h,n,u,f=row
    z=lambda d: tuple(sorted(([d//h] if d%h==0 and h>1 else [])+
                             [d]*(n//d)))
    a,b=z(q),z(p)
    assert sum(a)==sum(b)==n
    cycle=tuple(list(range(1,u))+[0]+list(range(u,n)))
    cen=list(centralizer(n,u))
    assert len(cen)==u*factorial(f)
    seen=set()
    counts=Counter()
    for x in every(a,tuple(range(n)),[0]*n):
        if x in seen or profile(prod(x,cycle))!=b:
            continue
        orbit={prod(prod(g,x),gg) for g,gg in cen}
        seen.update(orbit)
        G=PermutationGroup([Permutation(x),Permutation(cycle)])
        if not G.is_transitive():
            continue
        if not G.is_primitive(randomized=False):
            counts['imprimitive']+=1
            continue
        size=int(G.order())
        counts[size]+=1
        assert size>=n
    print(row, a,b,dict(counts))
    return dict(counts)

if __name__=='__main__':
    rows=list(candidates())
    print('p q m h n u f | zero | pole | primitive order or imprimitive : classes')
    assert len(rows)==15
    for row in rows:
        triples(row)
