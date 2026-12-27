"""Exact arithmetic checks for G2099--2115. No enumeration is used as a general proof."""
from fractions import Fraction as F
from math import gcd, isqrt
from itertools import permutations


def prime(x):
    return x >= 2 and all(x % i for i in range(2, isqrt(x) + 1))


def matrix(p):
    h, mod = p*p, p**3
    for c in range(1, p):
        prev = {}
        for r in range(p):
            t = c + p*r
            for u in range(1, p):
                N = t-h if u <= r else t+h
                D = t-p*u if u <= r else t+h-p*u
                entry = N*pow(D, -1, mod) % mod
                assert (c*c*(entry-1) - c*p*u - h*(u*u-r*u-c*(u <= r))) % mod == 0
                if r:
                    diff = entry-prev[u]
                    assert diff % h == 0
                    assert ((diff//h)*c*c + u+c*(r == u)) % p == 0
                prev[u] = entry
        assert sum(range(p)) % p == 0
    return p*(p-1)**2


def triples(p, e, P):
    h = p**e
    D = h*P
    assert prime(P) and P != p
    samples = residues = 0
    for d in range(1, e):
        A = p**d
        H = h//A
        total = set()
        for K in range(p, D, p):
            if (K-1) % P:
                continue
            t = h-(K-1)//P
            v = h-t
            for u in range(1, H):
                a, I = A*u, A*P*u
                J = (1-I-K) % D
                delta = int(a > t)
                b = t-a+delta*h
                assert J == b*P and gcd(b, h) == 1 and 0 < b < h
                assert I+J+K == 1+(1+delta)*D
                assert (I,J,K) not in total
                total.add((I,J,K))
                # Sum directly over six ordered pairs from (1922).
                R = sum(F(1+i+j+D*(i+j>D), 2*i*j)
                        for i,j,_ in permutations((I,J,K)))
                U = 2*(I*J+I*K+J*K)+(1+delta*D)*(I+J+K)
                assert R*a*b*K*P**2 == U
                N = 2*a*b+(v-delta*h)*(v-(delta+1)*h)
                assert N == 2*a*b+(a+b-h)*(a+b)
                assert (v*v*U-N) % K == 0 and abs(N) <= 4*h*h
                samples += 1
                if e == 2:
                    m = F(t-h, t-a) if delta == 0 else F(t+h, t+h-a)
                    assert F(N-2*a*b, t*b) == m
            # Isolate the surviving denominator b.
            bs = [(u, (t-A*u) % h) for u in range(1, H)]
            chosen = [(u,b,l) for u,b in bs if u % p
                      for l in range(H+1, b+1) if b % l == 0 and prime(l)]
            assert chosen
            u,b,l = chosen[0]
            a = A*u
            assert (a+b-h)*(a+b) % l
            assert all(x*A % l and (x == u or z % l) for x,z in bs)
            residues += 1
        assert len(total) == (H-1)*(h//p)
    return samples, residues


def certificates():
    entries = {
        7: [[(3,11),(4,29)], [(3,23),(5,37)], [(2,17),(4,31)],
            [(1,11),(5,13)], [(2,19),(3,13)], [(1,13),(4,17)]],
        49: [[(10,71),(15,53)], [(11,79),(15,107)], [(8,59),(10,73)],
             [(7,53),(9,67)], [(8,61),(12,89)], [(11,83),(13,97)]]}
    for H, rows in entries.items():
        for c, row in enumerate(rows, 1):
            assert len({j % 7 for j, l in row}) == 2
            for j,l in row:
                assert 0 <= j < H and prime(l) and l > H and (c+7*j) % l == 0
    return sum(len(row) for rows in entries.values() for row in rows)


def check_progressions(p, n, d):
    H, A = p**n, p**d
    L = H-H//p
    # Greatest prime factors by a sieve, including g = 1.
    g = [1]*(H*A)
    for l in range(2, len(g)):
        if g[l] == 1:
            for i in range(l, len(g), l):
                g[i] = l
    M0 = 1
    for j in range(1, H):
        if j % p:
            M0 *= j
    count = 0
    for c in range(1, A):
        if c % p == 0:
            continue
        good = {j % p for j in range(H) if g[c+A*j] > H}
        assert len(good) >= 2
        M = 1
        for j in range(H):
            if j % p != p-1:
                M *= c+A*j
        assert A*H*M > A**L*M0
        count += p
    return count


def main():
    print("G2114 direct prime witnesses:", certificates())
    count = sum(matrix(p) for p in range(7, 54) if prime(p))
    print("G2107 matrix entries mod p^3:", count)
    cases = [(7,2,11), (7,2,13), (11,2,13), (7,3,11), (7,3,13),
             (5,4,7), (3,5,7)]
    # The last two test only identities and selected denominators, outside the theorem.
    for row in cases:
        print("G2104/11 p,e,P", row, "triples, rows", triples(*row))
    n0 = 0
    for p in (7, 11, 13, 17, 19):
        for n in range(1, 5):
            for d in range(1, 5):
                if p**(d+n) <= 200000:
                    n0 += check_progressions(p, n, d)
    print("G2113 deletions checked:", n0)
    print("All integer, rational and residue checks passed.")


if __name__ == "__main__":
    main()
