"""Cross-check G2712--2715 by integer reduction modulo cyclotomic polynomials."""
from math import gcd
from collections import Counter
from random import Random
from flint import fmpz_poly as Poly

rng = Random(2714)


def eval_set(m, values, k):
    counts = Counter(k*x % m for x in values)
    return Poly([counts[t] for t in range(m)]) % Poly.cyclotomic(m)


def grid(p,q,A,B,L):
    K = A*B*L
    # Build disjoint cosets.  Filter out complete q-columns and p-rows.
    U,V = [],[]
    for h in range(L):
        if h == 0 or (h >= 2 and rng.randrange(2)):
            for t in range(B//q):
                for z in range(q-1):
                    if rng.randrange(2) or h == t == z == 0:
                        U.append(h+L*(t+z*(B//q)))
        else:
            for t in range(A//p):
                for z in range(p-1):
                    if rng.randrange(2) or (h,t,z) == (1,0,0):
                        V.append(h+L*(t+z*(A//p)))
    X = {(u+K//A*i) % K for u in U for i in range(A)}
    Y = {(v+K//B*i) % K for v in V for i in range(B)}
    assert X and Y and X.isdisjoint(Y)
    if (L%p == 0 and all((x+K//(A*p))%K in X for x in X)) or (
            L%q == 0 and all((x+K//(B*q))%K in Y for x in Y)):
        return None
    S = X | Y
    assert not eval_set(K,S,1) and eval_set(K,S,A) and eval_set(K,S,B)
    assert not all((x+K//p)%K in S for x in S)
    assert not all((x+K//q)%K in S for x in S)
    phi = Poly.cyclotomic(K)
    start = pow(A,-1,B)
    largest = first = 0
    for k in range(A*start,K,A*B):
        r = 1-k
        vec = Counter()
        for a in U:
            for b in V:
                w = (k*a+r*b) % K
                z = w % L
                s = (w//L)*pow(B,-1,A) % A
                t = (w//L)*pow(A,-1,B) % B
                assert (z+L*(B*s+A*t)-w)%K == 0
                vec[z,s,t] += 1
        compact = [0]*K
        for z in range(L):
            for s in range(A-A//p):
                for t in range(B-B//q):
                    s0,t0 = s % (A//p)+A-A//p, t % (B//q)+B-B//q
                    c = vec[z,s,t]-vec[z,s0,t]-vec[z,s,t0]+vec[z,s0,t0]
                    assert abs(c) < L
                    largest = max(largest,abs(c))
                    compact[(z+L*(B*s+A*t)) % K] += c
        exact = (eval_set(K,S,k)*eval_set(K,S,r)) % phi
        assert A*B*Poly(compact) % phi == exact
        if gcd(k,K)==A and gcd(r,K)==B:
            first += 1
            assert exact
    assert first == sum(gcd(j,L)==1 for j in range(L))
    return L,first,largest


def main():
    data = []
    for p,q in [(3,5),(3,7),(5,7),(5,3)]:
        for A,B in [(p,q),(p*p,q),(p,q*q)]:
            for L in (p,q,p*p,p*q):
                if A*B*L > 1800:
                    continue
                for trial in range(5):
                    result = grid(p,q,A,B,L)
                    if result:
                        data.append(result)
    assert data
    print("exact grids",len(data),"terms",sum(t[0] for t in data))
    print("first pairs nonzero",sum(t[1] for t in data))
    print("maximum L and largest integer coefficient",max(t[0] for t in data),
          max(t[2] for t in data))


if __name__ == "__main__":
    main()
