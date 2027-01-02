"""Arithmetic checks for G5619--G5633. No existence test for a Keller map."""
from math import gcd, lcm
from collections import Counter
from sympy import symbols, expand, simplify

q, c, u = symbols("q c u", nonzero=True)
# The displayed terms in G5629 have relative factors (1-u/c)^alpha.
def first(exponent):
    return expand((1-u/c)**exponent).diff(u).subs(u, 0)

gap = simplify(first((q+1)/4) - first(q/4))
assert simplify(gap + 1/(4*c)) == 0
print("difference at relative order two:", gap)

counts = Counter()
for z in range(1, 501):
    for j in range(2, (12*z+10)//5+1, 2):
        t = 2*z+1-j//2
        s, mu = j+z, 5*j-2
        g = gcd(s, 2*t)
        if any(i*s == mu for i in range(5)):
            continue
        if t % 3 == 0 and s % 3 == 0 and j > 2*z:
            counts["high three"] += 1
            ell, D = t//3, (5*j-2)//6
            assert j % 6 == 4 and z % 3 == 2 and j >= 2*z+6
            assert z >= 11 and 2*s < 9*z and t <= z-2
            if D <= 2*z and g > 2*ell:
                assert s == 12*ell and g == 6*ell
                assert (2*z-D)*5 == ell-4
        if t % 4 == 0 and s % 2 and j > z and g != 1:
            counts["odd four"] += 1
            ell = t//4
            assert ell % g == 0 and ell >= g >= 3 and s < 4*z and z >= 7
        if gcd(t, 8*s) == gcd(t, 4*s):
            continue
        assert t % (8*g) == mu % (4*g) == 0
        v, E, a = t//(8*g), s//g, mu//(4*g)
        B, M = 4*z+1, 4*mu
        assert E == 4*v+a and gcd(E, 16*v) == gcd(E, a) == 1
        assert a % 2 and a*g % 5 and 5*B == 20*s-M-3 and s < B
        assert gcd(t, 8*s) == 8*g
        counts["quarter grid"] += 1
        if a == 1:
            counts["a=1"] += 1
        elif E < 8*a:
            assert 2*s < M
            if E < 4*a or g % E:
                assert lcm(E, M) > B+2
            if lcm(E, M) > B+2:
                counts["G5633"] += 1
            else:
                assert 4*a < E < 8*a and g % E == 0
                counts["overlap window"] += 1
        else:
            counts["large E"] += 1
        for n in range(1, 8*g):
            if n % 4 != 0:
                assert gcd(n, 8*g) == gcd(n+4*g, 8*g)
            if n % 4 == 2:
                assert 2*g % gcd(n, 8*g) == 0

print("degree scan through z=500 (necessary conditions only)")
for name, number in sorted(counts.items()):
    print(name, number)
assert counts["quarter grid"] == sum(counts[k] for k in
    ("a=1", "G5633", "overlap window", "large E"))

# The grid permits a collision. No coefficients of a true model are prescribed.
a, v, g = 3, 4, 19
E, M = 4*v+a, 16*g*a
s, j = g*E, (4*g*a+2)//5
B = 4*(s-j)+1
m = 2
assert (j, s-j, B, E, M) == (46, 315, 1261, 19, 912)
assert (-13)*E-M == (-61)*E >= m*E-B-2
assert lcm(E, M) <= B+2
print("two possible leading degrees:", -13*E-M, -61*E)
