"""Verify the two small coset-cover examples without a group library."""
from itertools import permutations
from math import factorial

def compose(a,b):
    return tuple(a[i] for i in b)

def generated(gens,identity):
    queue = [identity]
    seen = {identity}
    for g in queue:
        for s in gens:
            h = compose(g,s)
            if h not in seen:
                queue.append(h)
                seen.add(h)
    return seen

def verify(p):
    n = p+2
    identity = tuple(range(n))
    m = (1,0,*range(2,n))
    gen = (1,0,*range(3,n),2)
    subgroup = generated([gen],identity)
    assert len(subgroup)==2*p
    intersection = [g for g in subgroup if sum(i!=j for i,j in enumerate(g))==2]
    assert intersection==[m]
    residual = len(subgroup)//len(generated(intersection,identity))
    coset = {}
    reps = []
    for g in permutations(identity):
        if g in coset:
            continue
        index = len(reps)
        reps.append(g)
        for k in subgroup:
            member = compose(g,k)
            assert member not in coset
            coset[member] = index
    action = [coset[compose(m,g)] for g in reps]
    fixed = sum(i==j for i,j in enumerate(action))
    assert all(action[j]==i for i,j in enumerate(action))
    assert (len(reps),fixed,residual)==(factorial(n)//(2*p),factorial(p-1),p)
    print(p,len(reps),fixed,len(reps)-fixed,residual)

print("p degree fixed moved stabilizer_quotient_order")
for prime in (3,5):
    verify(prime)
