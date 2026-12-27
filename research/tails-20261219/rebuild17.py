"""G218. Reconstruct outer data without the older enumerators, then compare sets."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from functools import cache
from math import gcd
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import sys


@cache
def splits(total, slots, low=1):
    if slots == 1:
        return ((total,),) if total >= low else ()
    return tuple((z,) + part for z in range(low, total // slots + 1)
                 for part in splits(total-z, slots-1, z))


def classify(g, u, v, vector):
    buckets = Counter()
    for z in vector:
        buckets[z // gcd(z, v)] += z
    if u > g+1:
        if len(buckets) > 1:
            return
        bound = {1: 4*g+2, 2: 4*g}.get(len(vector), 2*g+1)
        if u * next(iter(buckets)) > bound:
            return
    if g == 1:
        rho = [Fraction(v, u*z) for z in vector]
        if max(rho) <= 1 or len({x - int(x) for x in rho}) != 1:
            return
    return tuple(sorted(buckets.items()))


def outer(G):
    # Search p,q and then a,h. Reconstruct H from b instead of bounding m.
    for p in range(3, 4*G+3):
        for q in range(2, p):
            if gcd(p,q) > 1:
                continue
            for a in range(1, 3+2*G//(p-1)):
                for h in range(1, 1+(a+2*G-4)//(p-q)):
                    m = p*h+2-2*G-a
                    if m < max(6, a):
                        continue
                    for b in range(1, min(m, h-a+2, G)+1):
                        H, odd = divmod(q*h-m-b+2, 2)
                        if odd or H < 1 or b+H < 3 or q > 4*H+2:
                            continue
                        if (q-1)*(b-2) > 2*H:
                            continue
                        assert H+b <= G+1
                        match = defaultdict(list)
                        for B in splits(m,b):
                            key = classify(H, q, p, B)
                            if key:
                                match[key].append(B)
                        if not match:
                            continue
                        for A in splits(m,a):
                            key = classify(G, p, q, A)
                            if key not in match:
                                continue
                            if p > G+1 or q > H+1:
                                if key[0][0]*(a+b-1) > m:
                                    continue
                            for B in match[key]:
                                yield p,q,h,m,H,A,B


def groupings(vector, k):
    # Distribute labelled entries in input order. Sets remove repeated weights.
    groups = {tuple(() for _ in range(k))}
    for z in vector:
        groups = {row[:i] + (row[i]+(z,),) + row[i+1:]
                  for row in groups for i in range(k)}
    return {row for row in groups if all(row)}


def assignments(A, B, k):
    index = defaultdict(list)
    for V in groupings(B,k):
        index[tuple(map(sum,V))].append(V)
    return {tuple(sorted(zip(U,V))) for U in groupings(A,k)
            for V in index[tuple(map(sum,U))]}


def common(G,row):
    p,q,h,m,H,A,B = row
    d = [z*(p-q)//q for z in A]
    if sum(d) > 2*(G-H):
        return
    if sum(d) == 2 and H == G-1 and max((G-2)*i-z for i,z in zip(d,A)) < 0:
        return
    if H == G and h <= 5 and m*(12-m-len(A)) > (2*G-2-m)**2:
        return
    for k in range(1,min(len(A),len(B))+1):
        if (k-1)*(p-1) > G or (k-1)*(q-1) > H:
            break
        for groups in assignments(A,B,k):
            result = []
            for U,V in groups:
                t = U[0]//gcd(U[0],q)
                if not all(t*gcd(z,q)==z for z in U):
                    break
                if not all(t*gcd(z,p)==z for z in V):
                    break
                f = len(U)+len(V)-1
                if sum(U)<t*f:
                    break
                result.append((U,V,t,f))
            else:
                yield tuple(result)


def genus(u, t, ends, other, hats):
    # Riemann--Hurwitz for the order u*t cyclic cover of a sphere.
    r = u*t
    twice = 2-2*r + len(ends)*(r-1) + sum(r-z for z in other)
    twice += sum(r-u*n for n in hats)
    if twice >= 0 and twice%2 == 0 and (twice or t == 1 or len(ends) > 1):
        return twice//2


def old_local(p,q,U,V,t,f):
    M = sum(U)
    c = M//t-f+1
    r = p*t
    for hats in combinations_with_replacement([i for i in range(1,t+1) if t%i==0],c):
        g = genus(p,t,U,V,hats)
        if g is None:
            continue
        H = genus(q,t,V,U,hats) if t==1 else None
        if t==1 and H is None:
            continue
        if min(V)==r and min(hats)==t:
            # Common cyclic character condition when only the fixed poles ramify.
            if sum(pow(-(q*t//z),-1,r) for z in U) % r:
                continue
        R = (f-1)*(t-1) + t*c-sum(hats)
        yield U,V,t,hats,R,g,H


def special_local(p,q,U,V,t,f):
    # Determine orbit length from the cyclic character, not by factoring N.
    N = sum(U)//t
    r = p*t
    total = sum(pow(-(q*t//z),-1,r) for z in U)
    for z in V:
        # The zero orbit has length z. Use the inverse in its stabilizer.
        total += z * pow(q*t,-1,r//z)
    n, rem = divmod(gcd(total,r),p)
    assert rem==0
    assert n==gcd(t,N//gcd(N,p*q))
    hats = (n,)+(t,)*(N-f)
    g = genus(p,t,U,V,hats)
    H = genus(q,t,V,U,hats)
    if g is not None and H is not None:
        return U,V,(t,n,f,g,H)


def recon(G,row):
    p,q,h,m,H,A,B = row
    rotated, refined = set(), set()
    for alloc in common(G,row):
        k = len(alloc)
        for data in product(*(tuple(old_local(p,q,*x)) for x in alloc)):
            K, rem = divmod(G-(k-1)*(p-1)-sum(x[5] for x in data),p)
            if K < 0 or rem:
                continue
            if any(sum(data[j][3][0]-1 for j in range(k) if j!=i)>K for i in range(k)):
                continue
            assert 2*K + sum(x[4] for x in data) == h+2-len(A)-len(B)
            rotated.add((K,data))
        pieces = tuple(special_local(p,q,*x) for x in alloc)
        if not all(pieces):
            continue
        g1 = G - sum(x[2][3] for x in pieces) - (k-1)*(p-1)
        g2 = H - sum(x[2][4] for x in pieces) - (k-1)*(q-1)
        if g1<0 or g1%p or q*g1!=p*g2:
            continue
        K = g1//p
        N = sum(x[2][1] for x in pieces)
        deg = sum(x[2][0]*x[2][2] for x in pieces)
        for s in range(1,1+N//k):
            if any(x[2][1]%s for x in pieces):
                continue
            g0, rem = divmod(K-N+k+s-1,s)
            if g0<0 or rem:
                continue
            assert h==deg+N+2*s*(g0-1) and m%(s*s)==0
            refined.add((pieces,s,g0,K))
    return rotated, refined


@cache
def report(G):
    rows = sorted(outer(G))
    if len(rows)!=len(set(rows)):
        raise AssertionError("duplicate")
    return rows, [recon(G,row) for row in rows]


def cases(G=6):
    rows, obj = report(G)
    for i,(row,(_,refined)) in enumerate(zip(rows,obj),1):
        for j,r in enumerate(sorted(refined),1):
            yield (i,j),row,r


def compare(G):
    rows, obj = report(G)
    # Import prior routines only after the independent reconstruction is complete.
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"seven-20261215"))
    import fifth10
    old = sorted(fifth10.prev.coarse(G))
    assert rows == old
    for row,(rt,rf) in zip(rows,obj):
        assert sorted(rt) == sorted(fifth10.prev.after_rotation(G,row)), row
        assert sorted(rf) == sorted(fifth10.details(G,row)), row
    counts = (len(rows),) + tuple(i for data in zip(*obj)
                     for i in (sum(map(bool,data)),sum(map(len,data))))
    print("G",G,"coarse, rotated rows/records, special rows/records",*counts)
    print("  ordered table SHA256",sha256(repr(list(cases(G))).encode("ascii")).hexdigest())
    if G == 6:
        assert counts==(511,92,187,91,183)
        tally = Counter()
        for label,row,(pieces,s,g,K) in cases():
            k = len(pieces)
            N = sum(x[2][1] for x in pieces)
            t = 2*s*g+N >= s*(2*k-2)
            assert t == (2*K+2-N >= (2*s-2)*(k-2))
            tally[(k,K,t)] += 1
            if K:
                print("  K>0",label,*row,"|",pieces,s,g,K)
        print("  k K passes multiplicities",sorted(tally.items()))
        assert sum(n for (k,K,t),n in tally.items() if t)==151


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for G in (3,4,5,6):
        compare(G)
