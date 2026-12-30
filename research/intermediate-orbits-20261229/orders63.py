"""Independent small integer and permutation checks. These are not geometry tests."""
from collections import Counter
from itertools import product
from math import gcd


def cycles(perm):
    unused = set(range(len(perm)))
    res = []
    for x in range(len(perm)):
        if x not in unused:
            continue
        part = []
        while x in unused:
            unused.remove(x)
            part.append(x)
            x = perm[x]
        assert x == part[0]
        res.append(part)
    return res


def phase(p, q, m, h, r, u, f):
    assert gcd(h, r) == 1
    alpha = pow(q, -1, p)
    beta = (q*alpha-1)//p
    inv = pow(h, -1, r)
    assert alpha*q-beta*p == 1
    total = (alpha*q*m-beta*p*m)*inv % r
    assert total*h % r == m % r
    shift = [((2*i+1)**2+u) % r for i in range(u-1)]
    shift += [(total-sum(shift)) % r]
    perm = [((j+1) % u)*r+(v+shift[j]) % r for j in range(u) for v in range(r)]
    perm.extend(range(u*r, (u+f)*r))
    g = gcd(r, m)
    assert Counter(map(len, cycles(perm))) == Counter({u*r//g: g, 1: f*r})


def test():
    table = Counter()
    for p in range(3, 42):
        for q in range(2, p):
            if gcd(p, q) != 1:
                continue
            for m, h in product(range(1, 8), range(1, p+1)):
                if not ((q % h == 0 and (p*m-1) % h == 0) or
                        (p % h == 0 and (q*m-1) % h == 0)):
                    continue
                assert p*q*m % h == ((p+q)*m-1) % h == 0
                d, u = p*q*m//h, ((p+q)*m-1)//h
                assert d > u >= 2 and gcd(h, m) == 1
                if u == 2:
                    assert (p, h, m, d) == (q+1, q, 1, p)
                    table["two"] += 1
                if u == 3:
                    rows = [(2*q+1, 1, q, 2*q+1),
                            (2*q-2, 1, q-1, 2*q), (2*q-1, 2, 2*q-1, 2*q)]
                    i = rows.index((p, m, h, d))
                    table["three-" + str(i+1)] += 1
                    assert d + (d+p-1)//p == 2*q+2
                    if d >= 5:
                        assert 2*(p+q-1) >= 3*(d-2)
                if p <= 14 and m <= 4:
                    for r in range(1, 10):
                        if gcd(r, h) == 1:
                            phase(p, q, m, h, r, u, d-u)
                            table["phase"] += 1
    print("p=3..41, q=2..p-1, m=1..7, all permitted h")
    print("explicit phase checks for p<=14, m<=4 and all permitted r<=9")
    for k in sorted(table):
        print(k, table[k])


test()
