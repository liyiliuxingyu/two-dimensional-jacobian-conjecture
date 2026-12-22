"""Rooted integer trees, exact Schur elimination and the bound in G729."""
from collections import Counter
from itertools import product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

def labels(children, weights):
    # a[j]/det[j] is the (j,j) entry of the inverse of the subtree block.
    n = len(weights)
    a, det = [1]*n, [1]*n
    for j in reversed(range(n)):
        a[j] = prod(det[k] for k in children[j])
        det[j] = a[j]*weights[j]-sum(a[k]*(a[j]//det[k]) for k in children[j])
        if det[j] <= 0:
            return None
    p = [0]*n
    p[0] = a[0]
    for j in range(n):
        for k in children[j]:
            p[k], rem = divmod(a[k]*p[j],det[k])
            assert not rem
    return det[0], p

def check(par, weights, counts):
    n = len(par)
    kids = [[] for _ in par]
    for j in range(1,n):
        kids[par[j]].append(j)
    result = labels(kids, weights)
    if result is None:
        counts["not positive definite"] += 1
        return
    N, p = result
    assert all(weights[j]*p[j] == (p[par[j]] if j else N)+sum(p[k] for k in kids[j])
               for j in range(n)) and min(p)>0
    d, delta = gcd(N,p[0]), gcd(N,*p)
    T = sum((1-len(kids[j]))*v for j,v in enumerate(p))
    assert T <= 2*delta-d and (2*delta-d-T) % (2*delta) == 0
    counts["all"] += 1
    counts["strict" if T<2*delta-d else "equal"] += 1
    if min(weights) >= 2:
        j = 0
        while len(kids[j]) == 1:
            j, = kids[j]
        if not kids[j]:
            assert T == p[j] == d == 1
            counts["positive"] += 1
        elif len(kids[j])==2 and all(not kids[k] and weights[k]==2 for k in kids[j]):
            assert T == 0
            counts["zero"] += 1
        else:
            assert T < 0
            counts["negative"] += 1
        if 1 in p:
            assert T<=2-d
            counts["one"] += 1
            if d>1 and T==2-d:
                assert len(kids[j])==2 and p[j]==d
                counts["one sharp with d>1"] += 1
        if d>delta>1 and min(p)>delta:
            counts["new gcd case"] += 1

def sample(n,weights,counts):
    for parents in product(*(range(k) for k in range(1,n))):
        for c in product(weights, repeat=n):
            check((-1,)+parents,c,counts)

ordinary, extra = Counter(), Counter()
for n in range(1,7):
    sample(n, (2,3,4), ordinary)
sample(7,(2,3), ordinary)
for n in range(1,6):
    sample(n, (1,2,3,4), extra)
print("Weights 2-4:",sorted(ordinary.items()))
print("Allowing weight 1:",sorted(extra.items()))
assert ordinary["zero"] and ordinary["negative"] and ordinary["new gcd case"]
parts = Counter()
for k,limit in [(1,70),(2,48),(3,22),(4,12)]:
    for a in range(1,limit+1):
        for b in product(range(a),repeat=k):
            g = gcd(a,*b)
            h = (k-1)*a+2*g-gcd(a,sum(b))-sum(gcd(a,z) for z in b)
            assert h>=0 and h%(2*g)==0
            parts["strict" if h else "equal"] += 1
print("Complete residue tuples by arity 1 to 4:",sorted(parts.items()))
print("All rooted tree checks passed.")
