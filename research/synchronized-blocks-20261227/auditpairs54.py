"""Explain exactly the differences between the two bounded tests."""
from pairs54 import primes, np, inverse_vector, escape
from inequalities54 import independent
from collections import Counter


def wide(p,q,e):
    if q == e:
        return None
    b = pow(q*e,-1,p)
    if b*e >= p*p or (q*b*e-1) % (p*p) == 0:
        return None
    a = pow(p*e,-1,q)
    if (p*a-q*b) % e and (p*a+q*b) % e:
        return None
    return a,b


def main():
    tab = primes(4*65536)
    w = np.array(tab, dtype=np.int64)
    stats = Counter()
    for i,p in enumerate(tab):
        if p < 257 or p >= 65536:
            continue
        q = w[1:np.searchsorted(w,4*p)]
        q = q[q != p]
        inv = inverse_vector(q,p)
        for j,e in enumerate(tab[i+1:i+7],1):
            keep = escape(p,q,inv*pow(e,-1,p) % p,e)
            stats[j] += len(q)-int(keep.sum())
            for h in map(int,q[keep]):
                if not independent(p,h,e):
                    continue
                a,b = wide(p,h,e)
                assert a*e >= p*h or a % p == 0
                print("p q ell a b ell*a p*q a%p",p,h,e,a,b,e*a,p*h,a%p)
                stats[0] += 1
            q, inv = q[keep], inv[keep]
            if not len(q):
                break
        assert not len(q)
    assert stats[0] == 6 and sum(stats.values()) == 74639453+6
    print("differences",stats[0],"loose ranks",sorted(stats.items())[1:])


if __name__ == "__main__":
    main()
