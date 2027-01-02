"""Degree sets from partition lengths and an independent additive criterion."""
from itertools import product
from math import gcd

def lengths(M,bound):
    # All possible numbers of parts for each exact size, without counting orders.
    v = [{0}]+[set() for _ in range(bound)]
    for n in range(1,bound+1):
        v[n] = {k+1 for r in M if r<=n for k in v[n-r]}
    return v

def direct(M,bound):
    L = [lengths(S,bound) for S in M]
    answer=set()
    for n in range(1,bound+1):
        need = {(len(M)-1)*n+1}
        for T in L:
            need = {a-z for a in need for z in T[n] if a>=z}
        if 0 in need:
            answer.add(n)
    return answer

def bad_add(D,others,bound):
    C = {r-1 for M in others for r in M if r>1}
    possible = {0}
    for i in range(bound):
        if i in possible:
            possible.update(i+c for c in C if i+c<=bound)
    layer={0}
    result=set()
    for k in range(1,bound//min(D)+1):
        layer={n+d for d in D for n in layer if n+d<=bound}
        if k-1 in possible:
            result.update(layer)
    if C:
        a=min(D)
        q=gcd(a*gcd(*C),*(d-a for d in D))
        assert all((v-a)%q==0 for v in result)
    else:
        assert result==set(d for d in D if d<=bound)
    return result

def capacity(M,bound):
    # Minimal total occupied length for fixed defect, separately at each value.
    costs=[]
    for S in M:
        f=[0]+[bound+1]*(bound-1)
        for i in range(1,bound):
            for r in S:
                if 1<r<=i+1:
                    f[i]=min(f[i],f[i-r+1]+r)
        costs.append(f)
    good=set()
    for n in range(1,bound+1):
        deficits={0}
        for f in costs:
            deficits={d+i for i in range(n) if f[i]<=n for d in deficits if d+i<n}
        if n-1 in deficits:
            good.add(n)
    return good

families=[(1,),(1,2),(1,3),(1,4),(1,2,5),(1,4,7)]
bad=[(2,),(3,),(2,3),(2,6),(3,9),(4,6,10),(5,8,13)]
bound=72
count=0
for D in bad:
    for rest in product(families,repeat=2):
        M = (D,)+rest
        assert direct(M,bound)==bad_add(D,rest,bound)
        count+=1
print(f"one defective value: {count} tables through N={bound}")
count=0
for M in product(families,repeat=3):
    assert direct(M,bound)==capacity(M,bound)
    count+=1
print(f"all admit 1: {count} tables through N={bound}")
examples=[((3,9),(1,3)),((2,3),(1,)),((1,4),(1,7)),((1,2),(1,2))]
for M in examples:
    print(M,sorted(direct(M,30)))
assert direct(((3,9),(1,3)),100)==set(range(3,101,6))
assert direct(((1,2),(1,2)),100)==set(range(1,101))
