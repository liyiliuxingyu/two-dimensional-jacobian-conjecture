"""Local arithmetic of the axes. The enumeration does not solve (3826)."""
from fractions import Fraction
from itertools import product
from math import comb, gcd, factorial

for n in range(2, 16):
    for p in range(1, 21):
        integral = sum(Fraction((-1)**j * comb(p, j), n*j+1) for j in range(p+1))
        check = Fraction(1)
        for j in range(1, p+1):
            check *= Fraction(n*j, n*j+1)
        assert integral == check > 0
print("280 integral identities: PASS")

def chain(a, ns):
    m = 2*a+1
    B = 1
    costs = []
    for j, k in enumerate(ns):
        if a == 1:
            D, h = (3*k+1)*B, -k*B
        elif not j % 2:
            D, h = (m*k-2)*B, (1-a*k)*B
        else:
            v = k-1
            D, h = (a+m*v)*B, (1+2*v)*B
        assert D > B and gcd(h, D) == B
        if a == 1 or not j % 2:
            assert (a*D-1) % m == 0
            e0 = (a*D-1)//m
            chi = (1+a*e0)*D + (a*D+1)*h
        else:
            e0 = (a*B-1)//m
            chi = (a+1)*h-D+B*(a*e0+v*a*B)
        assert m*chi == D+B+a*D*B
        assert (1+a*D)*(1+a*B) == 1+a*m*chi
        assert gcd(chi, D) == B
        costs.append(chi)
        B = D
    L = B
    e = (a*L-1)//m
    assert m*e+1 == a*L and gcd(e,L) == 1
    common = gcd(e, *costs)
    if len(ns) % 2:
        assert common == 1
    else:
        assert a == 1
        for j, k in enumerate(ns):
            assert (2*k+1 if not j % 2 else k+1) % common == 0
    return common

for a in range(1, 7):
    count = left = 0
    for length in ([1,2,3,4,5,6] if a == 1 else [1,3,5]):
        for ns in product(range(1, 5), repeat=length):
            delta = chain(a, ns)
            count += 1
            left += int(delta > 1)
    print("a", a, "chains", count, "gcd>1 before G3863", left)
assert chain(1,[1,2]) == 3

# Count oriented single cycles preserving a fixed partition into blocks of size b.
# A cycle is recorded with its least entry first.
from itertools import combinations, permutations
for b, K in [(2,2),(2,3),(2,4),(3,2),(4,2)]:
    letters = list(range(b*K))
    still = moved = 0
    for l in range(2, len(letters)+1):
        for subset in combinations(letters, l):
            for tail in permutations(subset[1:]):
                c = (subset[0], *tail)
                perm = dict(zip(c, c[1:]+c[:1]))
                img = [{perm.get(i, i)//b for i in range(b*j, b*j+b)} for j in range(K)]
                if any(len(z) != 1 for z in img):
                    continue
                action = [next(iter(z)) for z in img]
                j = sum(k != u for k, u in enumerate(action))
                if j:
                    moved += 1
                    assert l-1 == b*(j-1)+b-1
                else:
                    still += 1
                    assert l <= b
    assert still == K*sum(comb(b,l)*factorial(l-1) for l in range(2,b+1))
    # j moving blocks in one cycle, arbitrary bijections up to the last,
    # and the resulting product on the first block must be a b-cycle.
    assert moved == sum(comb(K,j)*factorial(j-1)*factorial(b)**(j-1)*factorial(b-1)
                        for j in range(2,K+1))
    print("block size", b, "blocks", K, "fixed", still, "moving", moved)
print("finite checks: PASS")
