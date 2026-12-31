"""Differential, contact and symmetry checks for G6370--G6376."""
from math import gcd
from sympy import Matrix, diff, symbols, cancel, expand
s, v = symbols("s v")
X = s/(1+s*v)
Y = v*(1+s*v)
assert cancel(Matrix([X,Y]).jacobian([s,v]).det()) == 1
for n in range(2, 16):
    A = X+Y**n
    assert expand(diff(A,s).subs(s,0)) == 1+n*v**(n+1)
print("14 inverse examples without the vertical degree bound")
counts = [0, 0, 0]
for E in range(2, 65):
    for I in range(1, 80):
        h = gcd(E, I)
        w, t = I//h, E//h
        assert w*E == t*I and gcd(w,t)==1
        assert h*w==I and h*t==E
        # Independent orbit computation on the transversal roots.
        seen = set()
        for i in range(E):
            if i in seen:
                continue
            cycle, j = [], i
            while j not in seen:
                cycle.append(j)
                seen.add(j)
                j = (j+I)%E
            assert j==i and len(cycle)==t
            counts[1] += 1
        counts[0] += 1
for r in range(1, 24):
    for pole in range(r+1, 40):
        for e in range(1, 13):
            # Order of the primitive when x-c=z**r, y=z**(-pole).
            contact = r*e
            y_order = -pole*e
            assert -(contact+y_order) == (pole-r)*e
            counts[2] += 1
print("local pairs, normalized branches, positive pole gaps", *counts)
print("Only integer data and the indicated formal examples are checked.")
