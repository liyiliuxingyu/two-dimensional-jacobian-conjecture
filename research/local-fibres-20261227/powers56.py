"""Exact finite checks of G2960--G2973. No realization claim."""
from collections import Counter
from math import gcd, lcm
from itertools import combinations_with_replacement

def check_powers():
    stats = Counter()
    gaps = Counter()
    for v in range(1, 4):
        for mu in combinations_with_replacement(range(1, 9), v):
            for K in range(1, 4):
                l = K*v+1
                for L in range(1, 19):
                    B = L + K*sum(mu)
                    for j in range(1, 16):
                        if gcd(j, K) > 1 or B*j % l:
                            continue
                        W, R = B*j//l, j+K
                        Ac = B+v*W
                        A = Ac - R*sum(mu)
                        if A < 0 or A == L or any(j*m == W for m in mu):
                            continue
                        lam = gcd(B, Ac, *mu)
                        N = W//lam
                        d = gcd(j, N)
                        if d == N:
                            continue
                        b = 0 if K == 1 else pow(R, -1, K)
                        a = (R*b-1)//K
                        C = (b*A-a*L)//lam
                        M = [m//lam for m in mu]
                        assert gcd(N, C, *M) == 1
                        J = [A-L] + [j*m-W for m in mu]
                        phi = [gcd(A, L)] + [gcd(W,m) for m in mu]
                        assert sum(J)==0 and all(u % f == 0 for u,f in zip(J,phi))
                        div = gcd(*(u//f for u,f in zip(J,phi)))
                        degree = sum(max(0,u) for u in J)//lam
                        assert degree % div == 0
                        roots = []
                        for h in range(1, degree+1):
                            if degree % h != 0:
                                continue
                            if any((x*N-j) % h == 0 and (x*C-b+a) % h == 0
                                   and all((x*m-1) % h == 0 for m in M) for x in range(h)):
                                roots.append(h)
                        model = gcd(A-mu[0], L-mu[0], *(m-mu[0] for m in mu))//lam
                        assert roots == [h for h in range(1,model+1) if model%h==0]
                        assert div%model==0 and (d*model)%div==0
                        stats[(v, model > 1)] += 1
                        gaps[div//model] += 1
    print("integer data (v, nontrivial power):",sorted(stats.items()))
    print("formal order ratios:",sorted(gaps.items()))

def phase_test():
    stats = Counter()
    for phi in range(1, 85):
        divs = [n for n in range(1,phi+1) if phi%n==0]
        for lam in divs:
            for beta in [x for x in divs if lam%x==0]:
                for b1 in divs:
                    e = b1//gcd(lam,b1)
                    if e == 1:
                        continue
                    for bp in [x for x in divs if gcd(b1,lam)%x==0]:
                        plus, dep = lcm(beta,bp), lcm(beta,b1)
                        columns = {}
                        # Fix phase 0 at the local part and the prefix.
                        for i in range(0,phi,plus):
                            columns.setdefault(i%lam,Counter())[i%b1] += 1
                        sets = Counter(frozenset(col) for col in columns.values())
                        assert len(columns) == lam//plus
                        assert all(len(t)==e for t in sets)
                        assert len(set.union(*(set(x) for x in sets)))==e*len(sets)
                        assert len(sets)*e*plus == dep
                        assert all(u*dep == lam*e for u in sets.values())
                        assert all(c*lam*e == phi for col in columns.values() for c in col.values())
                        stats[(len(sets)>1, max(sets.values())>1)] += 1
    print("phase data (several groups, repeated):",sorted(stats.items()))

def examples():
    # Polynomial arithmetic, coefficients in ascending order.
    def der(f):
        return [i*c for i,c in enumerate(f)][1:]
    def mult(f,g):
        z=[0]*(len(f)+len(g)-1)
        for i,a in enumerate(f):
            for j,b in enumerate(g):
                z[i+j]+=a*b
        return z
    H=mult([0]*6+[-1,1],mult([2,1],[2,1]))
    F2=mult([0,-1,1],[2,1])
    left=mult(H,der(F2))
    right=mult(der(H),F2)
    assert [3*a-b for a,b in zip(left,right)] == [6*a for a in H]+[0,0]
    for j in range(1,501):
        assert gcd(3*j//gcd(3*j+6,6),2*j,j//gcd(j,2)) == j//gcd(j,2)
    assert der([0,0,60,0,0,-48,0,0,15]) == [0,120,0,0,-240,0,0,120]
    print("two explicit polynomial identities and 500 divisor ratios: OK")

if __name__ == "__main__":
    examples()
    check_powers()
    phase_test()
