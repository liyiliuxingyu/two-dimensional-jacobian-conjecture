"""Exact finite checks for G3660-3664. No surface is constructed here."""
from fractions import Fraction
from itertools import combinations
from sympy import Poly, diff, expand, resultant, symbols


def order(expr):
    return min(i for (i,), c in Poly(expr, v).terms() if c)


def sample(r, tilted):
    # Both models have critical axis x=v^r, including the nonconstant unit.
    g = (r+1)*x*v - v**(r+1)
    if tilted:
        g += (r+2)*x*v**2/2 - v**(r+2)
    unit = (r+1) + ((r+2)*v if tilted else 0)
    assert expand(diff(g, v)-(x-v**r)*unit) == 0
    height = expand(g.subs(x, v**r))
    f = resultant(t**r-x, y-height.subs(v, t), t)
    # Normalize independently of the elimination routine's sign convention.
    f = Poly(f, y).monic().as_expr()
    assert Poly(f, y).LC() == 1 and Poly(f, y).degree() == r
    W = Poly(f.subs(y, g), x, v).exquo(Poly((x-v**r)**2, x, v)).as_expr()
    wy = diff(f, y).subs({x: v**r, y: height})
    d2 = diff(g, v, 2).subs(x, v**r)
    W0 = W.subs(x, v**r)
    assert expand(2*r*r*v**(2*r-2)*W0 - d2*wy) == 0
    assert [order(z) for z in (d2, wy, W0)] == [r-1, r*r-1, r*(r-1)]
    # Remaining ordered roots after deleting the double pair.
    Q = Poly(g.subs({x: v**r, v: t}, simultaneous=True)-height, t)
    Q = Q.exquo(Poly((t-v)**2, t))
    assert expand(2*Q.as_expr().subs(t, v)-d2) == 0
    assert 2*order(d2)+order(W0)-4*order(d2) == (r-1)*(r-2)


def signs(S):
    return ((0 in S)-(1 in S))*((2 in S)-(3 in S))


def gram(n):
    # Exchange averaging over all ordered pairs of 2-subsets for fixed labels.
    sets = list(map(frozenset, combinations(range(n), 2)))
    sums, freq = [0]*3, [0]*3
    for S in sets:
        for T in sets:
            j = len(S & T)
            sums[j] += signs(S)*signs(T)
            freq[j] += 1
    cov = [Fraction(a, b) for a, b in zip(sums, freq)]
    assert [c/cov[2] for c in cov] == [
        Fraction(2, (n-2)*(n-3)), Fraction(-1, n-2), 1]
    assert sums == [4, -8, 4]
    assert 2*n-2 - Fraction(2*n*(n-3), n-2) == Fraction(4, n-2)


x, y, v, t = symbols("x y v t")
for model, maximum in [(False, 16), (True, 10)]:
    for r in range(1, maximum+1):
        sample(r, model)
    print("nonconstant unit", model, "multiplicities 1 through", maximum, "matched")
for n in range(4, 33):
    gram(n)
print("Ordered sum vector [4,-8,4] and exact index gap checked for n=4..32.")
