"""Recalculate G1837-38 by integer evaluation and Newton interpolation."""
from math import gcd, lcm
from pathlib import Path
import sympy as sp

t = sp.Symbol("t")
phi = sp.cyclotomic_poly(7,t,polys=True)
M = lcm(*range(1,161))

def row(n):
    def summand(j):
        # Work directly mod Phi_7, then compute an ordinary determinant
        # of degree <=25 in a fresh polynomial variable.
        s = 0
        for i in range(23,161,23):
            x = (j*n-(j-1)*i)%7
            y = (j*n-j*i)%7
            s += (t**x-t**y)*(M*(161+n)//(i*(161+n-i)))
        return sp.Poly(s,t).rem(phi).as_expr()
    return [summand(j) for j in range(2,7)]

def determinant(rows):
    A = sp.Matrix([row(n) for n in rows])
    values = [int(A.subs(t,i).det(method="bareiss")) for i in range(26)]
    acc = sp.Integer(0)
    term = sp.Integer(1)
    for d in range(26):
        acc += term*values[0]
        values = [b-a for a,b in zip(values,values[1:])]
        term = sp.expand(term*(t-d)/(d+1))
    assert acc.subs(t,-1)==A.subs(t,-1).det()
    return list(reversed([int(x) for x in sp.Poly(acc,t,domain=sp.ZZ).rem(phi).all_coeffs()]))

a = determinant([1,2,3,4,6])
b = determinant([2,3,4,6,8])
old = Path(__file__).with_name("reduction.log").read_text(encoding="utf8")
vector = next(s for s in old.splitlines() if s.startswith("primitive coefficients"))
assert [int(s) for s in vector.split()[2:]] == [i//gcd(*a) for i in a]
print("first minor agrees after division by content")
print("both minors interpolated from 26 integer determinants each; extra check at -1")
bad = {int(p) for p in sp.factorint(gcd(*a,*b)) if p>161}
assert bad=={163,167}
print("joint content has prime divisors > 161:",sorted(bad))
