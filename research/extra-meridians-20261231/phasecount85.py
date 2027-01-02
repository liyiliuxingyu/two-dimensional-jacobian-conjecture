"""Synthetic exact coefficient orbits for G5478--G5483. No existence test."""
from fractions import Fraction as Q
from math import lcm
from itertools import combinations
if not __debug__:
    raise RuntimeError('Enable assertions')

def degree(exps, i, j, t):
    for k in range(min(i,j)):
        if (exps[k]*t).denominator != 1:
            return exps[k]
    if i != j:
        return exps[min(i,j)]
    return None

totals = [0]*4
for B in range(2, 41):
    for n in range(1,B):
        support = sorted(set([Q(5),Q(2),Q(n,B),Q(1,B),Q(n//2+1,B),
                              Q(3*n,B),Q(B//2+1,B)]),reverse=True)
        s = len(support)
        b = [1]
        C = [Q(0)]
        for alpha in support:
            b.append(lcm(b[-1],alpha.denominator))
            C.append(C[-1]+alpha*(Q(1,b[-2])-Q(1,b[-1])))
        edge = [C[i]+support[i]/b[i] for i in range(s)]+[C[s]]
        assert all(r>t for r,t in zip(edge,edge[1:]))
        data = {}
        for d in range(1,B+1):
            i=sum(alpha*d>=1 for alpha in support)
            if d%b[i]:
                continue
            data[d]=i
            totals[0]+=1
            if i<s:
                assert b[i+1]>b[i] and b[i]*support[i]<1
            # Count agreement under each actual turn, excluding the original.
            orbit = [degree(support,i,i,t) for t in range(1,d)]
            assert orbit.count(None)==d//b[i]-1
            assert sum(r for r in orbit if r is not None)==d*C[i]
            assert (d*d*C[i]).denominator==1
            totals[1]+=d-1
        for d,e in combinations(data,2):
            i,j=data[d],data[e]
            if i==j:
                continue
            assert d<1/support[i]<=b[i+1]<=e
            for a,c,u,v in ((i,j,d,e),(j,i,e,d)):
                orbit = [degree(support,a,c,t) for t in range(v)]
                assert None not in orbit
                assert sum(orbit)==v*edge[i]
                assert (sum(orbit)*u).denominator==1
                assert edge[i]>C[s]
                totals[2]+=1
                totals[3]+=v
print('synthetic B=2..40: admitted degree, self rotations, ordered cross pairs, cross rotations')
print(*totals)
print('All sampled phase counts, strict inequalities and integrality checks passed.')
print('No polynomial map or actual boundary tree is asserted.')
