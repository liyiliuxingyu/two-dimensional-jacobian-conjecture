"""Eliminate the high coefficients of equation (149), using the free d_1.
Coefficients are in GF(p)[e_0,e_2,...,e_{n-1}].  All divisions are by units.
"""
from functools import lru_cache
from math import isqrt
import sympy as sp
from sympy.polys.rings import ring


def profiles(n, p, lam):
    assert n >= 2 and sp.isprime(p) and p > 4*n
    assert (16*(4*n-3)*lam**2 + 24*lam - 3) % p == 0
    assert (32*(4*n-3)*lam + 24) % p != 0
    weights = (n, *range(n-2, 0, -1))
    R, *variables = ring(",".join("e"+str(n-i) for i in weights), sp.GF(p))
    E = [variables[0], R.zero, *variables[1:], R.one]
    eta = E[0]
    D = [R.zero]*(2*n+1)
    D[0] = -(eta**2)/4
    D[2*n] = R(lam)

    def product(a, b):
        r = [R.zero]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i+j] = r[i+j] + x*y
        return r

    E2 = product(E, E)
    E3 = product(E2, E)
    E4 = product(E2, E2)

    def coeff(pol, k):
        return pol[k] if 0 <= k < len(pol) else R.zero

    def residual(k):
        # [w^k] 16 F with alpha=d1*d2/3, beta=-eta*d2/3.
        s = -3*E4[k] + 6*eta*coeff(E3, k) - 12*D[1]*coeff(E2, k-1)
        s -= 8*eta*D[2]*coeff(E, k-2)
        if k == 3:
            s -= 16*D[1]*D[2]
        for i in range(max(0, k-2*n), min(k, 2*n)+1):
            j = k-i
            s += D[i]*(16*(2*j-3)*D[j] + 24*E2[j] - 24*eta*coeff(E,j))
        return s + 16*D[1]*coeff(D, k-1)

    assert not residual(4*n)
    pivots = []
    for i in range(2*n-1, 0, -1):
        k = 2*n+i
        pivot = (16*(4*n+2*i-6)*lam+24 if i>1 else 16*(4*n-3)*lam+12) % p
        before = residual(k)
        D[i] = R.one
        assert pivot and residual(k)-before == R(pivot)
        D[i] = -before*pow(pivot, -1, p)
        assert not residual(k)
        pivots.append(pivot)
    assert all(not residual(k) for k in range(4))
    equations = []
    for k in range(2*n, 3, -1):
        terms = {m:int(a)%p for m,a in residual(k).items() if a}
        assert all(sum(t*w for t,w in zip(m, weights)) == 4*n-k for m in terms)
        equations.append((4*n-k, terms))
    print("n",n,"prime",p,"lambda",lam,"pivots x16",pivots,flush=True)
    return weights, equations


@lru_cache(None)
def monomials(weights, degree):
    if not weights:
        return [()] if degree == 0 else []
    return [(i,)+x for i in range(degree//weights[0]+1)
            for x in monomials(weights[1:], degree-i*weights[0])]


def specialize(weights, equations, keep):
    positions = tuple(i for i,w in enumerate(weights) if w in keep)
    remove = tuple(i for i,w in enumerate(weights) if w not in keep)
    assert positions
    result = []
    for degree, terms in equations:
        h = {tuple(m[i] for i in positions):c for m,c in terms.items()
             if not any(m[i] for i in remove)}
        if h:
            result.append((degree, h))
    return tuple(weights[i] for i in positions), result
