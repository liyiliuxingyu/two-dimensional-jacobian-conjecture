"""G1808–1817. Exact enumeration at D=161 and independent checks in the group ring."""
from fractions import Fraction as Q
from math import lcm
from sympy import cyclotomic_poly, Symbol, divisors, factorint

def exceeds(n, k):
    return any(k < d <= 2*k for d in divisors(n))

counts = [[], [], []]
for c in range(6, 1001):
    k, D = 2*c-1, 2*(c-1)**2-1
    if not exceeds(D, k):
        counts[0].append(c)
    elif max(factorint(D)) > k:
        P = max(factorint(D))
        assert k < P < 2*k and 2*(D//P) < k
        counts[1].append(c)
    else:
        counts[2].append(c)
assert counts[2][0] == 38
print("6..1000 by G1812 / additional G1817 / undecided:", list(map(len, counts)))
print("first undecided:", counts[2][:12])
print("c=38: D=2737 factors", factorint(2737))

# Represent C_D by the additive residues Z/DZ, and evaluate by
# mapping a coefficient vector to Q[X]/Phi_D.  Work over Z after
# clearing all denominators in the first variation.
P, h, k = 23, 7, 19
D, m = P*h, 2*k
L = lcm(*range(1, D))
T = Symbol("T")
assert list(reversed(cyclotomic_poly(h, T, polys=True).all_coeffs())) == [1]*h

def vanishes(a, n):
    a = list(a)
    phi = list(reversed(cyclotomic_poly(n, T, polys=True).all_coeffs()))
    du = len(phi)-1
    for i in range(len(a)-1, du-1, -1):
        if a[i]:
            for j in range(du+1):
                a[i-du+j] -= a[i]*phi[j]
    return not any(a)

# One group of common elements has y exponents Y, and a,b have exponents 0,B.
def group_row(n, B, Y):
    a = [0]*h
    for y in Y:
        for u in range(1, h):
            w = L//(P*u)+L//(D+n-P*u)
            a[(y*(n-P*u))%h] += w
            a[(y*(n-P*u)+B*P*u)%h] -= w
    return a

tested = 0
for B in range(1, h):
    pool = [i for i in range(h) if i not in (0, B)]
    for mask in range(1, 1 << len(pool)):
        Y = [i for j, i in enumerate(pool) if (mask >> j)&1]
        rows = [group_row(n, B, Y) for n in range(1, 1+2*h)]
        assert any(len(set(row)) != 1 for row in rows)
        tested += 1
print("G1815b, h=7, P=23, nonempty groups rejected exactly:", tested)

# G1813 directly, without splitting off the coset terms or using G1815.
def derivative(E, n):
    a = [0]*D
    for j in range(1, D):
        w = L//j
        for x in E:
            for y in E:
                a[(j*x+(n-j)*y)%D] += w
    return a

B = 1
common = [2*P+i*h for i in range(m-P)]
plus, minus = [common+[i*h+b*P for i in range(P)] for b in (0, B)]
assert len(set(plus)) == len(set(minus)) == m
for n in range(1, k+1):
    row = [0]*D
    for x, y in zip(plus, minus):
        row[x*n%D] += 1
        row[y*n%D] -= 1
    assert vanishes(row, D)
print("G1814b, explicit distinct sets have identical first 19 power sums")
for n in (1, h, h+1, k):
    diff = [x-y for x, y in zip(derivative(plus, n), derivative(minus, n))]
    assert not vanishes(diff, D)
    for z0 in common:
        for u in range(1, h):
            w = P*(L//(P*u)+L//(D+n-P*u))
            diff[(n-P*u)*z0%D] -= w
            diff[((n-P*u)*z0+P*B*P*u)%D] += w
    assert vanishes(diff, D)
print("G1813 and G1815 agree and separate these sets at n=1,7,8,19")
for n in range(1,h+1):
    for u in range(1,h):
        w = h-u
        v = (Q(1,(n+w*P)*(n+h+w*P))-Q(1,n*(n+h)))/P
        check = v+Q(w*(2*n+h), n**2*(n+h)**2)
        assert check.numerator%P == 0 and check.denominator%P != 0
print("G1816b, exact reductions at all 42 pairs n,u")
