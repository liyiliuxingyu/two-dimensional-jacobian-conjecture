"""Relative trace by multiplication matrices and exact slope tests."""
from math import gcd
from fractions import Fraction as Q

from sympy import Poly, diff, expand, rem, symbols

x, y, t = symbols("x y t")


def average(T, G):
    P = Poly(T - t, y)
    r = P.degree()
    diag = 0
    for j in range(r):
        diag += Poly(rem(G*y**j, T-t, y), y).nth(j)
    return expand(diag/r)


passed = 0
for r in range(2, 10):
    for k in (1, 2, 3):
        T = (y**r + y + 1) if r % 2 else (y**r + 3*y + 5)
        F = x + T**k
        G = y + F**2
        assert expand(diff(F,x)*diff(G,y)-diff(F,y)*diff(G,x)) == 1
        z = -Poly(T, y).nth(r-1)/r
        assert expand(average(T, G) - (x+t**k)**2 - z) == 0
        assert expand(average(T, G-F**2) - z) == 0
        passed += 1

# The leading term survives, but without the constant determinant
# the average can instead lie outside C(F).
for r in range(2, 13):
    T = y**r
    F = x + T**2
    G = T + y
    assert average(T, G) == t
    assert diff(G, y).has(y)
    assert (2*r) % r == 0 and r % (2*r) != 0

# F=x+y^n has a mate y and allows the indicated fields of index >1.
# Do not reverse the sufficient gcd test.
counts = [0, 0]
for n in range(2, 43):
    for b in range(1, 35):
        r = gcd(n, b)
        if r == 1:
            counts[0] += 1
        else:
            assert n % r == b % r == 0 and 1 % r != 0
            counts[1] += 1

tests = losses = exceptional = 0
for s in range(5, 27):
    for B in range(3, s+13):
        for M in range(1, B):
            for mi in range(1, B-M+1):
                if B <= s+2 and M > (s+1)*mi-1:
                    assert (B, M, mi) == (s+2, s+1, 1)
                    for ell in range(2, B):
                        assert (M+1)*ell <= (s+1)*B
                        exceptional += 1
                # Saturate the two slope inequalities using a common
                # height; only the ordered comparisons are being tested.
                for t0 in (1, 2, 7):
                    gap = Q((M-mi)*t0, s*mi-1)
                    a = max(0, 1-gap)
                    b = a + gap
                    D = s*b+t0
                    z = b+M*t0
                    assert z == a+mi*(D-s*a)
                    if M <= (s+1)*mi-1 or (M+1)*D <= (s+1)*z:
                        assert gap <= t0
                    tests += 1
                    if gap > t0:
                        losses += 1
                        assert M > s
                        assert (B-2)*(gap-t0) <= (B-s-1)*b
print("Keller averages", passed, "non-Keller controls", 11)
print("gcd grid", *counts)
print("saturated comparisons", tests, "positive excesses", losses)
print("first face integer checks", exceptional)
print("Exact comparisons passed. No global existence tested.")
