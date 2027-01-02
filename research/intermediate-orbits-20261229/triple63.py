"""Local rank-zero and pair-averaging checks for G3693-3702."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction
from sympy import expand, symbols, diff, Rational

x, v = symbols("x v")


def val(poly):
    return min(i for (i,), c in poly.expand().as_poly(v).terms() if c)


def model(a):
    # Y=x*v. On x=v^a the Jacobian vanishes to order two.
    X = x**2 + Rational(4, a-1)*x*v**a - v**(2*a)/a
    Y = x*v
    jac = diff(X,x)*diff(Y,v)-diff(X,v)*diff(Y,x)
    assert expand(jac-2*(x-v**a)**2) == 0
    mu = X.subs(v,0).as_poly(x).degree()+val(X.subs(x,0))
    assert val(X.subs(x,v**a)) == 2*a
    tangent = diff(Y.subs(x,v**a),v)/v
    assert 6*val(tangent)+3 == 3*(mu-3)
    if a % 2:
        assert X.subs({x:-x,v:-v},simultaneous=True) == X
        assert 3*val((tangent/v)**2) == 6*(mu//2-3)


def signed(pair):
    return ((0 in pair)-(1 in pair))*((2 in pair)-(3 in pair))


def kernel(n):
    triples = list(map(frozenset, combinations(range(n),3)))
    weights = {s:sum(signed(v) for v in combinations(s,2)) for s in triples}
    assert sum(weights.values()) == 0
    freq, sums = Counter(), Counter()
    for s, t in product(triples, repeat=2):
        j = len(s & t)
        freq[j] += 1
        sums[j] += weights[s]*weights[t]
        if s == triples[0]:
            counts = Counter(len(set(a)&set(b)) for a in combinations(s,2)
                             for b in combinations(t,2))
            m = j*(j-1)//2
            assert (counts[2],counts[1],counts[0]) == (m,4*j-2*m,9-4*j+m)
            assert sum(i in t and k not in t for i in s for k in s
                       if i != k) == j*(3-j)
    for j in range(4):
        rhs = 2*(n-1)*(n-6)*j+36-(n-1)*(n-2)*j*(3-j)
        assert Fraction(sums[j],freq[j])*n*(n-1)*(n-2)*(n-3) == 4*rhs


for a in range(2, 23):
    model(a)
print("Rank-zero nodal charts a=2..22 and odd quotient charts matched.")
for bits in product((0,1), repeat=3):
    if sum(bits)<=2:
        extra = sum(bits[i]*bits[j] for i in range(3) for j in range(3) if i!=j)
        assert extra<=sum(bits)
print("All local extra-pair supports of size at most two checked.")
for n in range(6,17):
    kernel(n)
print("All ordered pairs of 3-subsets for n=6..16 matched the moment kernel.")
