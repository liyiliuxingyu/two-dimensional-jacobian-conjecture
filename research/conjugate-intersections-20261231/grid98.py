"""Exact rational checks for G6454--6466. Finite matrices are not Keller pairs."""
from fractions import Fraction as Q
from itertools import product, combinations
from collections import Counter

totals = Counter()
for t,s in [(2,2),(2,3),(3,2),(3,3),(3,4),(4,3),(4,4)]:
    for pattern in product([0,1],repeat=t*s-1):
        z=(1,)+pattern
        rows=[sum(z[j*s:j*s+s]) for j in range(t)]
        cols=[sum(z[j::s]) for j in range(s)]
        if len(set(rows)-{0})>1 or len(set(cols)-{0})>1:
            continue
        mF,mG,mI,mJ=rows[0],cols[0],sum(z),1
        assert mF*mG<=mI*mJ
        additive = all(s*t*z[i*s+j]==t*rows[i]+s*cols[j]-mI
                       for i in range(t) for j in range(s))
        if additive:
            assert mF==s or mG==t
        totals['additive' if additive else 'strict'] += 1
print("constant nonzero row and column counts",dict(totals))

# Translation invariant squared distances from cyclic incidence representations.
tested=sharp=0
for n in range(2,13):
    # Regular cyclic action on Z/n with one vector for each translate.
    divs = [i for i in range(1,n+1) if n%i==0]
    blocks={d: set(range(0,n,n//d)) for d in divs}
    for size in range(1,min(5,n)):
        for extra in combinations(range(1,n),size-1):
            S={0,*extra}
            orbit=[{(i+j)%n for j in S} for i in range(n)]
            distances=[len(S.symmetric_difference(u))//2 for u in orbit]
            rho={k:Q(sum(distances[i] for i in b),k)
                 for k,b in blocks.items()}
            for f,g in combinations(divs,2):
                F,G=blocks[f],blocks[g]
                J=F&G
                I={(i+j)%n for i in F for j in G}
                assert len(I)*len(J)==f*g
                assert rho[len(J)]<=min(rho[f],rho[g])<=max(rho[f],rho[g])<=rho[len(I)]
                w=rho[f]+rho[g]-rho[len(I)]-rho[len(J)]
                assert w>=0
                if len(J)<min(f,g):
                    tested+=1
                    sharp+=int(w==0)
                    def avg(B):
                        return [Q(sum(i in orbit[k] for i in B),len(B))
                                for k in range(n)]
                    rows=[avg(b) for b in (J,F,G,I)]
                    assert sum((a-b-c+d)**2 for a,b,c,d in zip(*rows))==w
print("incomparable cyclic squares",tested,"equalities",sharp)
assert tested>sharp>0
# Numerically plausible but forbidden biquadratic data in G6466.
for r in range(0,42,2):
    f=g=h=2*r+2
    i=f+g+h-2*r
    assert 2*f < i < 2*f+2*g-4*r
print("biquadratic numerical tests only; no geometric existence asserted")
