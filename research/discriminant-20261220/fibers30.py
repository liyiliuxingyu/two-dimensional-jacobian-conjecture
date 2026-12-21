"""Enumerate integer relaxations of G643 independently of the case split G644.
Tuples are unordered pairs of positive integers (multiplicity, Delta).
A necessary lower bound suffices to reject a row, never to certify existence.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd


def partitions(n, length, lo=(1, 1)):
    if length == 0:
        if n == 0:
            yield ()
        return
    # Lexicographic (e,d), but product e*d need not increase!
    if length == 1:
        for e in range(lo[0], n+1):
            if n % e == 0 and (e, n//e) >= lo:
                yield ((e, n//e),)
        return
    for e in range(lo[0], n//length + 1):
        for d in range(lo[1] if e == lo[0] else 1,
                       (n-(length-1)*e)//e+1):
            for others in partitions(n-e*d, length-1, (e, d)):
                yield ((e, d),)+others


def positive_dot(weights, total):
    """All positive integral n with sum d[j]*n[j]=total."""
    if not weights:
        if not total:
            yield ()
        return
    w = weights[0]
    for i in range(1, (total-sum(weights[1:]))//w+1):
        for rest in positive_dot(weights[1:], total-i*w):
            yield (i,)+rest


def common(E, N, e, n):
    # Distinct orbits: use only their leading monomials relative to a simple sheet.
    top = max(E*n, e*N)
    if E*n != e*N:
        return top
    # At most gcd(E,N) of the first orbit can match any given leading term.
    t = F(gcd(E, N)*e, 1)
    return top-t*(F(N, E)-F(1, max(e, E)))


def test(rows, H, stats):
    e, d = zip(*rows)
    if max(e) == 1:
        return
    cnt = e.count(1)
    key = min(cnt, 2)
    stats[key, 0] += 1
    for i, E in enumerate(e):
        cost = (E-2)*d[i]
        cost += sum((min(E,r)+int(E != r and min(E,r) >= 2))*q
                    for j,(r,q) in enumerate(rows) if i != j)
        if cost > H*E:
            return
    stats[key, 1] += 1
    if cnt >= 2:
        for j in range(1, cnt):
            for i in range(j):
                if sum((E+1)*q for k,(E,q) in enumerate(rows)
                       if k not in (i,j)) > 2*H:
                    return
    stats[key, 2] += 1
    assert cnt, (rows,H)
    for t in positive_dot(d[1:], H+d[0]):
        stats[key, 3] += 1
        for i,(E,N) in enumerate(zip(e[1:], t), 1):
            # leading coefficient splits E into equal sets of size gcd(E,N).
            cost = (E-2+(E-gcd(E,N))*(N-1))*d[i]+N*d[0]
            for j, n in enumerate(t, 1):
                if j != i:
                    cost += d[j]*common(E,N,e[j],n)
            if cost > E*H:
                break
        else:
            raise AssertionError((rows,H,t))


def run():
    grand = Counter()
    for a in range(2, 7):
        for R in range(2, a+2):
            if (a+1)%R:
                continue
            H = a-(a+1)//R
            counts = Counter()
            for z in partitions(a*R, a):
                test(z, H, counts)
            grand.update(counts)
            print("a R H",a,R,H,"mixed",sum(counts[i,0] for i in range(3)),
                  "leading orders tested",counts[1,3]+counts[2,3])
    for i in range(3):
        print("simple components", ("0","1","2+")[i],
              "inputs, row survivors, pair survivors, leading orders, final",
              *(grand[i,j] for j in range(4)),0)
    assert grand[1,3] and grand[2,0] and grand[0,0]


if __name__ == "__main__":
    run()
