"""Exact checks of the local lengths, residues and polynomial identities in G7088--7107."""
from fractions import Fraction as Q
from math import gcd
import sympy as sp

rows = small = long = 0
for s in range(1, 21):
    for N in range(1, 45):
        for A in range(5, 52):
            if (N*A-1) % s:
                continue
            assert gcd(s, N) == gcd(s, A) == 1
            q, R = divmod(N, s)
            for r in (1, 2, 11):
                rows += 1
                rho = 1 + Q(A, r*s)
                assert (r*rho).denominator == s
                points = q
                loss = Q()
                if R:
                    c = (R*A-1)//s
                    assert gcd(c, R) == 1
                    first = rho-Q(1, r*s*R)
                    assert r*first == r+Q(c, R)
                    assert (r*first).denominator == R
                    assert [j for j in range(1, R+1)
                            if (r*j*first).denominator == 1] == [R]
                    assert max((r*j)//(r*s) for j in range(1,R+1)) == 0
                    points += 1
                    loss = r*R*(R-1)*(rho-first)
                    small += 1
                assert loss+points == 1+Q(N-1, s)
                long += q
print("Pole profiles", rows, "short orbit profiles", small, "long points", long)

Y, X, V, T, lam = sp.symbols("Y X V T lam")
jets = 0
for s, N in [(1,5), (2,9), (3,7), (4,13), (5,11), (7,12)]:
    n, R = divmod(N,s)
    roots = [2+j for j in range(n)]
    polys = [sp.prod(X-b for b in roots if b != a) for a in roots]
    base = sp.prod(X-b for b in roots)
    for j,a in enumerate(roots):
        initial = Y**R * base.subs(X,Y**s)
        modulus = Y**s-a
        for i,pol in enumerate(polys):
            local = Y**R*sp.sympify(pol).subs(X,Y**s)
            assert (sp.rem(local,modulus,Y)==0) == (i!=j)
            if i != j:
                # The derivative quotient at a root is independent of the chosen conjugate.
                assert sp.rem(sp.diff(local,Y)*(a-roots[i])-sp.diff(initial,Y),modulus,Y)==0
            jets += 1
print("Conjugate principal parts and derivative quotients", jets)

tests = 0
for q in range(1,9):
    for shift in (-7, 0, 4):
        sites = list(range(1,q))
        f = sp.prod(V-b for b in sites)
        vals = {b: (b+shift)**4 - 3*b for b in sites}
        h = sp.interpolate(list(vals.items()), V) if sites else sp.Integer(0)
        U = f*T+h
        P = lam + V*U
        for b in sites:
            term, rem = sp.div(sp.expand(P-lam-b*vals[b]), V-b, V)
            assert rem == 0
            assert sp.expand((V-b)*(term-U)-b*(U-vals[b]))==0
            assert sp.expand(term - sp.cancel(V*f/(V-b))*T -
                             sp.cancel((V*h-b*vals[b])/(V-b)))==0
            tests += 1
print("Cross-factor and interpolation identities", tests)
sums = 0
for N in range(1,28):
    values = {0}
    for k in range(1,18):
        values = {x+y for x in values for y in range(N+1)}
        assert values == set(range(k*N+1))
        sums += len(values)-1
print("Low monomial decompositions in the integral case", sums)
print("Only polynomial identities and finite local models are checked.")
