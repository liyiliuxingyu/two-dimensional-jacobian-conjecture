"""Independent upper sets of polygon/terminal signatures, p=3,q=2.
The only shared code is the input calculation (G408-411); no polygon22 import.
Enumerate lattice endpoints, allow any order after the first edge,
and forget the location along a segment when testing a terminal or split.
"""
from functools import lru_cache
from math import gcd
from two22 import multi, single, original_charts

if not __debug__:
    raise RuntimeError("Enable assertions")
memo = lru_cache(maxsize=None)
inputs = [(B,3*B,ell,B-T,M) for B,T,ell,M in single()]
inputs += [r[:5] for r in original_charts(multi())]
cap = max(r[4] for r in inputs)
one = {(0,0)}


def join(x, y):
    return {(m+n,a+b) for m,a in x for n,b in y if a+b <= cap}


def pack(total,slots,coins):
    # Each coin represents one entire nonzero orbit. At fixed weight
    # and pole sums only the minimum number of orbits matters.
    need = [{} for _ in range(total+1)]
    need[0][(0,0)] = 0
    for weight,order,cost in coins:
        for i in range(weight,total+1):
            for (a,b),count in need[i-weight].items():
                if count<slots and b+cost<=cap:
                    z=a+order,b+cost
                    need[i][z]=min(need[i].get(z,slots+1),count+1)
    return set(need[total])


@memo
def branch(m, j):
    if j < 0:
        return one
    if j == 0:
        return set()
    out = set()
    # Try total degrees independently of the segment width.
    for degree in range(1,cap+1):
        if degree*(5*m-1) == 6*m*j:
            if any((degree*s)%(6*m)==0 for s in (1,2,3)):
                out.add((m, degree))
    if m < 2 or gcd(m,j) == 1:
        return out
    for ell in range(2,5*m):
        if ell % m == 0 or (ell*j)%m:
            continue
        # f is the denominator of ell*j/(m*(ell-1)).
        h = ell*j//m
        f = (ell-1)//gcd(h,ell-1)
        if f > m:
            continue
        for z in range(0,m):
            if (m-z)%f:
                continue
            initial = one
            if z:
                if (z*h-j)%(ell-1):
                    continue
                initial = branch(z,(z*h-j)//(ell-1))
            if not initial:
                continue
            coins = set()
            for r in range(1,min(m-1,(m-z)//f)+1):
                num = f*(r*h-j)
                if num%(ell-1):
                    continue
                for count,deg in branch(r,num//(ell-1)):
                    coins.add((r,count*f,deg))
            out.update(join(initial,pack((m-z)//f,(ell-bool(z))//f,coins)))
    return out


@memo
def chain(x,y,required=0):
    if x < y:
        return one
    options = set()
    for v in range(1,y):
        for u in range(x):
            g = gcd(y-v,x-u)
            r,k = (x-u)//g,(y-v)//g
            w = r*y-k*x
            if w < r or r<=k or (y*(r-k))%w:
                continue
            ell = y*(r-k)//w
            if (required and ell != required) or not (1<ell<y):
                continue
            if (ell-1)%k or v*ell == y:
                continue
            tail = chain(u,v)
            if not tail:
                continue
            coins = set()
            for mu in range(1,g+1):
                for count,degree in branch(mu,(r-k)*mu-w):
                    coins.add((mu,k*count,degree))
            options.update(join(tail,pack(g,(ell-1)//k,coins)))
    return options


if __name__ == "__main__":
    candidates = []
    print("weaker test", len(inputs), "degree cap", cap)
    for key in sorted(set(r[:3] for r in inputs)):
        height,width,ell = key
        assert width > height > 0
        superset = chain(x=width,y=height,required=ell)
        matches = [row for row in inputs if row[:3]==key and row[3:] in superset]
        print(key, "bounded options", len(superset), "matches", len(matches),flush=True)
        candidates.extend(matches)
    print("surviving", len(candidates))
    for row in candidates:
        print(row)
