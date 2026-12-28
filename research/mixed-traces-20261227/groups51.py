"""G2298-2306. Exact synthetic branch permutations, no assumed Keller realization."""
from functools import reduce
from math import factorial, gcd
from sympy.combinatorics import Permutation, PermutationGroup

if not __debug__:
    raise RuntimeError("Enable assertions")


def ring(p, x):
    a = [x]
    while p(a[-1]) != x:
        a.append(p(a[-1]))
    return a


def boundary(gens):
    return reduce(lambda x,y: x*y, gens)


def model(stages, arity, leaf_count, shift):
    # A quotient tree of cycles meeting only at index 0.
    # The sum of shifts around each lifted cycle is 1.
    d, phi = stages[0]
    s = arity[0]
    w = leaf_count//s
    assert s*w == leaf_count and gcd(phi, leaf_count) == 1
    r = 1+d*w
    n = 1+(r-1)*s
    coarse = []
    for j in range(s):
        indices = [0]+list(range(1+j*(r-1), 1+(j+1)*(r-1)))
        cyc = [i*phi+a for a in range(phi) for i in indices]
        coarse.append(Permutation([cyc], size=n*phi))
    assert len(ring(boundary(coarse),0)) == phi*n
    if len(stages) == 1:
        assert w == 1
        return coarse
    children = model(stages[1:], arity[1:], w, shift)
    orbit = ring(boundary(children),0)
    assert len(orbit) == r*phi
    gens = []
    for j, tau in enumerate(coarse):
        dest = ring(tau,0)
        # Independent shifts identify boundaries without fixing coordinates.
        off = ((j+1)*shift) % len(dest)
        image = dict(zip(orbit,dest[off:]+dest[:off],strict=True))
        new = [Permutation([[image[i] for i in cyc] for cyc in gen.cyclic_form],
                           size=phi*n) for gen in children]
        assert boundary(new) == tau
        gens.extend(new)
    assert boundary(gens) == boundary(coarse)
    return gens


def test(stages, arity, shift=0):
    t = 1
    for s in arity:
        t *= s
    gens = model(stages, arity, t, shift)
    n = gens[0].size
    e = (1+stages[-1][0])*stages[-1][1]
    assert len(gens) == t and all([len(c) for c in g.cyclic_form] == [e] for g in gens)
    sigma = boundary(gens)
    order = ring(sigma,0)
    assert len(order) == n
    delta = gcd(*(phi for d,phi in stages))
    blocks = []
    rotations = []
    for b in range(1,n):
        if n % b:
            continue
        orbits = [order[j::n//b] for j in range(n//b)]
        owner = {x:j for j,block in enumerate(orbits) for x in block}
        if all(len({owner[g(x)] for x in block}) == 1
               for block in orbits for g in gens):
            blocks.append(b)
        u = sigma**(n//b)
        if all(u*g == g*u for g in gens):
            rotations.append(b)
    divisors = [j for j in range(1,delta+1) if delta%j == 0]
    assert blocks == rotations == divisors
    E, m = e//delta, n//delta
    expected = delta**m*factorial(m)
    if E%2 or delta%2 == 0:
        expected //= 2
    actual = PermutationGroup(gens).order()
    assert actual == expected, (stages,arity,e,n,actual,expected)
    return n,e,delta,actual


single = []
for s in range(2,6):
    for d in range(1,5):
        for phi in range(1,6):
            if gcd(phi,s) != 1 or phi*(1+s*d)>36:
                continue
            single.append(test([(d,phi)],[s]))
print("G2306 single level",len(single),"max sheets",max(x[0] for x in single))
for seq in [[(2,3),(7,1)],[(1,3),(4,1)],[(1,5),(2,3)],[(1,9),(4,3)]]:
    # These groups test tree gluing, without imposing the additional
    # congruences cutting out actual single-axis contact trees.
    for shift in (0, 2):
        n,e,delta,order = test(seq,[2,2],shift)
        print("depth 2",seq,"shift",shift,"N,e,delta,order",n,e,delta,order)
