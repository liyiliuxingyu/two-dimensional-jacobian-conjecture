"""Exact checks of G6128-6144. These are not tests of existence of a map."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
import sympy as sy


def equal(lhs, rhs):
    assert sy.cancel(lhs-rhs) == 0


p, q, m, s, C, a, c, x = sy.symbols("p q m s C a c x")
T = a+3+(a+1)*a**2
equal(x**2/(a+1) + (a*x+c)**2/(a+3),
      c**2/T + (x+(a+1)*a*c/T)**2*T/(a+3)/(a+1))
F = (p+q)*m - p*q*s
K = p*q - p - q + C
equal(K/m - (1/s - 1/m)*(p*q-K), (m*C-F)/(m*s))
equal(q*(m-1)-2*m-m*(q*C-2), -q*(1+m*(C-1)))
equal((p*q-q)-(p*q-p-q), p)
print("Single-sheet projection and residual minimum verified by polynomial identities.")


# For each outer orbit use all divisibility and short-cycle restrictions.
rows = small = 0
candidates = set()
for p in range(3, 18):
    for q in range(2, p):
        if gcd(p,q)>1:
            continue
        for m,h,r in product(range(1,14), range(1,p+1), range(1,7)):
            if not ((q%h == 0 and (p*m-1)%h == 0) or
                    (p%h == 0 and (q*m-1)%h == 0)):
                continue
            if gcd(h,r)>1:
                continue
            M = p*q*r*m//h
            s = ((p+q)*m-1)*r//h
            assert (p+q)*M-p*q*s == p*q*r//h >= q
            assert M-s >= 2 or M <= 4
            rows += 1
            if (p,q)==(3,2) and M-s <= 2:
                candidates.add((M,s,h,m,r))
                if M-s==2:
                    a=M-3
                    assert 2*(a+1)*a*a > M*s
                    small += 1
print("Numerical outer-orbit rows:", rows)
print("One orbit, p=3 q=2, up to two fixed sheets:", sorted(candidates))
print("Checks with exactly two fixed sheets:", small)


# Compute a full quadratic form and independently expand its diagonal corrections.
count = 0
for e in product(range(2,9),repeat=3):
    for heights in [(1,1,1),(-2,-3,-4),(0,7,-2)]:
        off = {(0,1):Q(1,3), (0,2):Q(2,5), (1,2):Q(7,2)}
        def cross(i,j):
            return off[tuple(sorted((i,j)))]
        diag = [Q(-heights[i]-sum((e[j]-1)*cross(i,j)
                                   for j in range(3) if j!=i),e[i])
                for i in range(3)]
        full = sum((e[i]-1)**2*diag[i] for i in range(3))
        full += 2*sum((e[i]-1)*(e[j]-1)*v for (i,j),v in off.items())
        lower = -sum(Q((v-1)**2,v)*h for v,h in zip(e,heights))
        gain = sum((e[i]-1)*(e[j]-1)*(Q(1,e[i])+Q(1,e[j]))*v
                   for (i,j),v in off.items())
        assert gain > 0 and full == lower + gain
        count += 1
print("Three-row adjunction identities over the rationals:",count)
