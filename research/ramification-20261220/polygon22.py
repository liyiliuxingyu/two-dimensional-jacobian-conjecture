"""G412. Recursion of all positive-width leading edges and high roots.
The integers in the dynamic program count projected pole orders and
field degree. All tests imposed are necessary only, for p=3 and q=2.
"""
from fractions import Fraction as Q
from functools import cache
from math import gcd
from two22 import single, multi, original_charts

if not __debug__:
    raise RuntimeError("Enable assertions")


def integer(x):
    assert x.denominator == 1
    return x.numerator


def add(L, R):
    return {(c+h, b+d) for c,b in L for h,d in R}


def scaled(G, f):
    return {(h*f, d) for h,d in G}


empty = frozenset({(0, 0)})


@cache
def node(m, J, limit):
    """G253-256. The first output is sum of terminal m times the
    extension of the current Puiseux denominator. The second is sum M.
    limit is N(1-d) at entry. J=m*N(1-d)-N*E is constant on a segment.
    """
    assert m >= 1 and J > 0 and limit > 0
    result = set()
    for s in (1, 2, 3):
        v = Q(s*J, 5*m-1)
        if v.denominator == 1 and gcd(s, integer(v)) == 1 and 5*v/s < limit:
            result.add((m, integer(6*m*v/s)))
    if gcd(m,J) == 1:
        return frozenset(result)
    for ell in range(2, min(5*m,2+m*J)):
        if ell % m == 0 or ell*J % m:
            continue
        D = Q(ell*J,m*(ell-1))
        f = D.denominator
        if D >= limit or f > m or (ell-1)%f:
            continue
        T = Q(J,ell-1)
        # A root at zero does not enlarge the denominator.
        for zero in range(m%f, m, f):
            if ell*zero == m:
                continue
            z = empty
            if ell*zero > m:
                j = zero*D-T
                if j.denominator != 1 or j >= J:
                    continue
                z = node(zero, integer(j), D)
            if not z:
                continue
            parts = orbits((m-zero)//f, (ell-int(zero>0))//f, f, D, T, m,
                           zero==0 and f==1)
            result.update(add(z, parts))
    return frozenset(result)


@cache
def orbits(size, count, f, D, T, bound, multiple):
    """Nonzero orbits. At most count distinct orbits, with total of
    the representative multiplicities equal to size. Different orbits
    of equal multiplicity are allowed. Repeated orders do not matter.
    """
    if size == 0:
        return empty
    if count == 0:
        return frozenset()
    result = set()
    for mu in range(1, min(size-int(multiple), bound-1)+1):
        j = f*(mu*D-T)
        if j==0 or j.denominator != 1:
            continue
        one = empty
        if j>0:
            one = scaled(node(mu,integer(j),f*D),f)
        if not one:
            continue
        rest = orbits(size-mu, count-1, f, D, T, bound, False)
        result.update(add(one, rest))
    return frozenset(result)


@cache
def polygon(a, n, previous=0, first=0):
    """G251. Output (B-T_c, M_c) at this vertex, before imposing the
    actual line degree. Dropping C to 1 weakens the conditions.
    """
    if a < n:
        return empty
    if a == n:
        return frozenset()
    out = set()
    for ell in ([first] if first else range(2,n)):
        if ell < 2 or ell >= n:
            continue
        slope = 1+Q((a-n)*ell,n*(ell-1))
        R, K = slope.numerator, slope.denominator
        if previous and slope>=previous:
            continue
        delta = R-K
        W = R*n-K*a
        if W < R or (ell-1)%K:
            continue
        assert n*delta==ell*W
        for j in range(1,(n-1)//K+1):
            L, b = n-j*K, a-j*R
            if b<0 or L*ell==n:
                continue
            D = orbits(j, (ell-1)//K, K, Q(delta,K), Q(W,K), n, False)
            if not D:
                continue
            # Each nonzero representative contributes K*sum m*F already.
            below = polygon(b,L,slope)
            out.update(add(D, below))
    return frozenset(out)


if __name__ == "__main__":
    rows = [(B,3*B,l,B-T,M,1,T,B,1) for B,T,l,M in single()]
    multirows = list(multi())
    assert all((p,q,k)==(3,2,1) for p,q,K,k,R,nu,T,M in multirows)
    rows += list(original_charts(multirows))
    print("checks", len(rows), flush=True)
    remaining = []
    for b,a,l in sorted({r[:3] for r in rows}):
        allowed = polygon(a,b,0,l)
        group = [r for r in rows if r[:3]==(b,a,l)]
        ok = [r for r in group if r[3:5] in allowed]
        print((b,a,l), "distinct sums", len(allowed), "in group", len(group),
              "survive", len(ok), flush=True)
        remaining += ok
    print("remaining", len(remaining))
    for row in remaining:
        print(row)
