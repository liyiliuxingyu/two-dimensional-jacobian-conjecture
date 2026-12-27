"""Direct permutation checks, independent of group identifications."""
from itertools import permutations,combinations
from collections import Counter
from math import comb


def cycle(n,seq):
    u = list(range(n))
    seq = list(seq)
    for i,j in zip(seq,seq[1:]+seq[:1]):
        u[i] = j
    return tuple(u)


def compose(a,b):
    return tuple(a[j] for j in b)


def inverse(a):
    v = list(range(len(a)))
    for i,j in enumerate(a):
        v[j] = i
    return tuple(v)


def comm(a,b):
    return compose(compose(a,b),inverse(compose(b,a)))


def supp(a):
    return {i for i,j in enumerate(a) if i!=j}


def lengths(a):
    seen = set()
    out = []
    for i in range(len(a)):
        if i in seen:
            continue
        x,n = i,0
        while x not in seen:
            seen.add(x)
            x,n = a[x],n+1
        assert x==i
        out.append(n)
    return sorted(out)


def induced(a,sets):
    labels = {v:i for i,v in enumerate(sets)}
    return tuple(labels[tuple(sorted(a[x] for x in v))] for v in sets)


def total(gen):
    x = tuple(range(len(gen[0])))
    for g in gen:
        x = compose(x,g)
    return x


def genus(gen):
    n = len(gen[0])
    assert total(gen)==tuple(range(n))
    layers = {0}
    while True:
        larger = layers | {g[i] for g in gen for i in layers}
        if larger==layers:
            break
        layers = larger
    assert len(layers)==n
    twice = 2-2*n+sum(n-len(lengths(g)) for g in gen)
    assert twice>=0 and twice%2==0
    return twice//2


def bounds():
    ps = list(permutations(range(5)))
    count = 0
    for a in ps:
        for b in ps:
            I = supp(a)&supp(b)
            assert supp(comm(a,b)) <= I|{a[x] for x in I}|{b[x] for x in I}
            count += 1
    print("commutator inclusions on five points",count)
    for n in range(9,35):
        base = {1,2,3}
        moments = Counter(len(base.intersection(S)) for S in combinations(range(1,n),3))
        tot = sum(moments.values())
        assert (n-1)*sum(k*v for k,v in moments.items())==9*tot
        assert (n-1)*(n-2)*sum(k*(k-1)*v for k,v in moments.items())==36*tot
        assert moments[0]>0
    print("two moments at n=9..34; zero-intersection cases at n=9",
          comb(5,3),"of",comb(8,3))
    cases = 0
    for n in range(9,51):
        pairs = list(combinations(range(n),2))
        for E in range(2,n+1):
            a = cycle(n,range(E))
            i = len(pairs)-len(lengths(induced(a,pairs)))
            assert i==(n-E)*(E-1)+comb(E,2)-E//2
            cases += 1
    print("pair-index evaluations",cases)


def finite_examples():
    n = 15
    generators = [cycle(n,seq) for seq in
                  [range(5),range(4,9),range(8,13),(0,1,2,13,14)]]
    boundary = inverse(total(generators))
    assert lengths(boundary)==[n]
    gens = generators+[boundary]
    gy = genus(gens)
    assert gy==1
    pairs = list(combinations(range(n),2))
    triples = list(combinations(range(n),3))
    gp = genus([induced(a,pairs) for a in gens])
    gt = genus([induced(a,triples) for a in gens])
    assert 2*(gp-gy)==1-comb(n,2)-n//2+n+4*(4*(n-1)-10-2)
    print("sphere tuple 5,5,5,5,15; natural, pair, triple genera",gy,gp,gt)
    # Cartesian lifts: an extra meridian in the kernel makes the action transitive.
    for k in range(1,8):
        lifted = [tuple(k*a[i]+j for i in range(n) for j in range(k)) for a in generators]
        extra = tuple(i*k+(j+1)%k for i in range(n) for j in range(k))
        z = lifted+[extra]
        end = inverse(total(z))
        assert all(l%n==0 for l in lengths(end))
        gz = genus(z+[end])
        assert all(n*k-len(lengths(g))==k*4 for g in lifted)
        assert 2*gz==2+2*k*(gy-1)+k-len(lengths(end))+n*(k-1)
    print("equal fibre covers k=1..7; boundary and genus identities passed")


def transitive_kernel():
    # Coordinate permutations on F_2^n with the transitive translation kernel.
    # Extra generators translate by the coordinate vectors.
    for n in range(5,11):
        def lin(pi):
            return tuple(sum(((x>>j)&1)<<pi[j] for j in range(n)) for x in range(1<<n))
        threshold = 1<<n
        for k in range(2,n+1):
            v = lin(cycle(n,range(k)))
            for c in (0,1,3,5,(1<<n)-1):
                moved = sum(i!=(c^j) for i,j in enumerate(v))
                threshold = min(threshold,moved)
        assert threshold==1<<(n-1)
    print("affine actions of degrees 32..1024; one-half support attained")


if __name__=="__main__":
    bounds()
    finite_examples()
    transitive_kernel()
    print("Permutation data only; no geometric realization assumed.")
