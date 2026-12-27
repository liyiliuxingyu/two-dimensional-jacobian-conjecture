"""G2290-99. Orbit, contact and period tests on integer tree data."""
from itertools import combinations
from math import gcd
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")


def profiles(q, support):
    # A q-th root has a canonical exponent modulo q. No numerical roots.
    return {tuple(a*j % q for j in support) for a in range(q)}


def one(a, supp, e, f):
    j = gcd(a, *supp)
    if gcd(e,j)>1:
        return
    pts = profiles(a,supp)
    t = len(pts)
    assert t*j == a
    dist = [next(i for i,v in zip(supp,p) if v) for p in pts if any(p)]
    if set(dist) != set(supp):   # use exactly the true splitting depths
        return
    N = e+sum(dist)
    source = {}
    for d in supp:
        phi = N-d-sum(min(x,d) for x in dist)
        if d % (phi*j*f):
            return
        source[d] = (d//phi,phi)
    assert gcd(t, N*f) == gcd(N, a) == 1
    assert 2*supp[0] >= e
    # Put k=t*k0, L0=N*f*k0. The first ratio of G2294 does not depend on k0.
    k = 3*t
    L0 = 3*N*f
    assert k//gcd(k,L0) == f*k//gcd(f*k,L0) == t
    assert (a*L0) % (j*f*k) == 0 and a*L0//(j*f*k) == N
    assert gcd(N,*supp) == gcd(e,*supp) == gcd(*(p for _,p in source.values()))
    # Recover the depths using only target orders and multiplicities.
    target = Counter(source[d][0] for d in dist)
    M, L = t, 0
    recovered = []
    for D,h in sorted(target.items()):
        assert (N-L) % (1+D*M) == 0
        phi = (N-L)//(1+D*M)
        d = D*phi
        assert M % (M-h) == 0
        M, L = M-h,L+h*d
        recovered.append(d)
    assert M == 1 and N-L == e and tuple(recovered) == supp
    return len(supp)


freq = Counter()
for size in (1,2):
    for supp in combinations(range(1,31),size):
        for a in range(2,15):
            if size == 2 and not 1 < gcd(a,supp[0]) < a:
                continue
            for e in range(supp[-1]+1, 2*supp[0]+1):
                for f in range(1,4):
                    val = one(a,supp,e,f)
                    if val:
                        freq[val] += 1
assert freq[2]
print("G2294-99 single-axis data by number of splits",sorted(freq.items()))

# Two orbits, one retained central direction at depth d2 per first group.
multi = 0
for c in range(3,16,2):
    for h in range(2,12,2):
        for D1 in range(1,31):
            q = c*h
            if gcd(c,2*D1)>1 or (2*D1+1)%(h-1):
                continue
            d1 = 2*h*D1
            d2 = d1+1
            E = d1+h
            assert E%h == 0
            # First orbit is missing its second term. Mark by -1.
            u = {(v[0],-1) for v in profiles(q,[d1])}
            v = profiles(q,[d1,d2])
            pts = u | v
            assert len(u) == c and len(v) == q and len(pts) == c+q
            def delta(x,y):
                return E if x==y else d2 if x[0]==y[0] else d1
            sums = {sum(delta(x,y) for y in pts) for x in pts}
            assert len(sums) == 1
            N = sums.pop()
            phi1 = N-len(pts)*d1
            phi2 = phi1-(h+1)*(d2-d1)
            assert d1 == D1*phi1 and d2%phi2==0 and phi2>0
            # f_i=j_i=1, a_i=c,q respectively. p factored out, B0=k=c.
            assert (N*c)%q == 0
            L0 = N*c//q
            assert c//gcd(c,L0) == gcd(len(u),len(v)) == min(len(u),len(v))
            multi += 1
print("G2291-93 simultaneous unequal orbits",multi)
# Contact rows without the split order hypothesis are insufficient.
assert 3+1 == 2*2 and 1%(3-1) != 0  # a=t=2, B0=1, L0=2, e=3, d=1
print("G2290a omitted: formal row (a,t,e,d,N)=(2,2,3,1,4) excluded")
