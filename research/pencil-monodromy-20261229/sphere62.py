"""G3595-97. All primitive actions and admissible exterior passports in the
three bounded spherical cases. Permutations act from the left."""
from collections import Counter
from itertools import permutations,product
from math import lcm,gcd

def mul(p,q):
    return tuple(map(p.__getitem__,q))
def inv(p):
    return tuple(p.index(i) for i in range(len(p)))
def orb(gens,i):
    todo=[i]
    for j in todo:
        for g in gens:
            if g[j] not in todo:
                todo.append(g[j])
    return frozenset(todo)
def orbits(gens,n):
    S=set(range(n))
    while S:
        I=orb(gens,min(S))
        S-=I
        yield I
def typ(g,I=None):
    if I is None:
        I=range(len(g))
    S=set(I)
    out=[]
    while S:
        C=orb([g],next(iter(S)))
        assert C<=S
        S-=C
        out.append(len(C))
    return tuple(sorted(out))
def order(g):
    return lcm(*typ(g))
def generated(gens):
    gens=tuple(gens)
    e=tuple(range(len(gens[0])))
    todo=[e]
    seen={e}
    for x in todo:
        for g in gens:
            y=mul(x,g)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return frozenset(todo)
def model(c):
    N=4 if c<5 else 5
    size=12*c//(6-c)
    S=list(permutations(range(N)))
    for x,y in product(S,repeat=2):
        if not (order(x)==2 and order(y)==3 and order(mul(x,y))==c):
            continue
        G=generated([x,y])
        if len(G)==size:
            print("orders",2,3,c,"model",x,y,"size",len(G))
            return G,x,y
    raise AssertionError(c)
def max_reps(G):
    e=tuple(range(len(next(iter(G)))))
    one=frozenset([e])
    subs=[one]
    gen={one:[]}
    for S in subs:
        remaining=set(G-S)
        while remaining:
            x=min(remaining)
            T=generated(gen[S]+[x])
            if T not in gen:
                subs.append(T)
                gen[T]=gen[S]+[x]
            remaining-={mul(h,x) for h in S}
    maximal={S for S in subs if S<G and not any(S<T<G for T in subs)}
    print("subgroups",len(subs),"maximal",len(maximal))
    while maximal:
        S=min(maximal,key=lambda s:(len(s),sorted(s)))
        for g in G:
            maximal.discard(frozenset(mul(mul(g,h),inv(g)) for h in S))
        yield S
def action(G,S):
    cosets=[]
    rem=set(G)
    while rem:
        C=frozenset(mul(min(rem),h) for h in S)
        rem-=C
        cosets.append(C)
    label={g:i for i,C in enumerate(cosets) for g in C}
    return {g:tuple(label[mul(g,min(C))] for C in cosets) for g in G}
def chart(x,y,z,p,q,I):
    d=len(I)
    long=[v for v in typ(z,I) if v>1]
    if len(long)!=1 or long[0]==d:
        return None
    u=long[0]
    den=(p+q)*d-p*q*u
    if den<=0 or p*q%den or d%den:
        return None
    h,m=p*q//den,d//den
    if h>1 and not ((q%h==0 and (p*m-1)%h==0) or
                    (p%h==0 and (q*m-1)%h==0)):
        return None
    zero=tuple(sorted([q]*(d//q)+([d%q] if d%q else [])))
    pole=tuple(sorted([p]*(d//p)+([d%p] if d%p else [])))
    if typ(x,I)!=zero or typ(y,I)!=pole:
        return None
    return (d,m,h,u)
def scan(G):
    n=len(next(iter(G)))
    orders={x:order(x) for x in G}
    found=Counter()
    for x,y in product(G,repeat=2):
        p,q=orders[y],orders[x]
        if not (p>q>1 and gcd(p,q)==1):
            continue
        z=inv(mul(x,y))
        rows=[chart(x,y,z,p,q,I) for I in orbits([x,y],n)]
        if None in rows:
            continue
        fixed={j for j in range(n) if z[j]==j}
        B=[g for g in G if all(g[j]==j for j in fixed)]
        if generated(B+[x,y])!=G:
            continue
        if generated({mul(mul(g,k),inv(g)) for g in G for k in B})!=G:
            continue
        key=(p,q,tuple(sorted(rows)),len(generated([x,y])),len(B))
        found[key]+=1
    return found
for c in (3,4,5):
    G,x,y=model(c)
    for S in max_reps(G):
        A=action(G,S)
        P=frozenset(A.values())
        if len(P)!=len(G):
            print("skip unfaithful degree",len(A[x]))
            continue
        n=len(A[x])
        profiles=[typ(A[t]) for t in (x,y,inv(mul(x,y)))]
        assert sum(map(len,profiles))==n+2
        print("primitive degree",n,"branch",*profiles)
        found=scan(P)
        for key,num in sorted(found.items()):
            print("p,q,orbits(d,m,h,u),|H|,|max K|",*key,"pairs",num)
        if not found:
            print("no survivors")
