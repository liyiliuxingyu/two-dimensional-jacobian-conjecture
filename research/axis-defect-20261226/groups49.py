"""G2025-31, G2049-50. Exact computations over cyclotomic fields."""
from flint import fmpz_poly as Z
from itertools import product
from functools import cache
from math import comb


def rank(columns, P):
    # No division. Reduction in Z[x]/(Phi_n), a domain.
    pivots = {}
    for v in columns:
        while v:
            key = min(v)
            if key not in pivots:
                pivots[key] = v
                break
            a, b = pivots[key][key], v[key]
            v = {j: c for j in v.keys() | pivots[key].keys()
                 if (c := (a*v.get(j, 0)-b*pivots[key].get(j, 0)) % P)}
    return len(pivots)


def compare(n):
    P = Z.cyclotomic(n)
    roots = [Z([0]*i + [1]) % P for i in range(n)]
    one = roots[0]
    end = 5*(n-1)
    all_indices = tuple(range(n))
    full = (1 << n)-1
    weights = {d: tuple(sorted({(i+j) % n
                                for i, j in product(range(n), repeat=2)
                                if 2*i+3*j <= d and (d-2*i-3*j) % n == 0}))
               for d in range(end+n)}
    assert all(weights[d] == all_indices for d in range(end, end+n))

    @cache
    def fourier(chars, E):
        return rank(({j: roots[(i*j) % n] for j in E} for i in chars), P)

    def fiber(E):
        # Homogeneous product of z^3-zeta^j v^2, then reduce against z^n,v^n.
        coefficients = [one]
        for j in E:
            coefficients = [((coefficients+[0])[i] -
                             roots[j]*([0]+coefficients)[i]) % P
                            for i in range(len(coefficients)+1)]
        terms = {(3*(len(E)-i), 2*i): c for i, c in enumerate(coefficients)
                 if c and 3*(len(E)-i) < n and 2*i < n}
        cols = ({(a+u, b+v): c for (u, v), c in terms.items()
                 if a+u < n and b+v < n}
                for a, b in product(range(n), repeat=2))
        return n*n-rank(cols, P)

    loss, rho, delta = {}, {}, {}
    records = set()
    order = []
    for mask in range(full+1):
        E = tuple(i for i in range(n) if mask >> i & 1)
        k = len(E)
        b = fiber(E)
        loss[mask] = 2*(b-n*k)
        delta[mask] = sum(k-fourier(weights[d], E) for d in range(end))
        rho[mask] = k+6*comb(k, 2)-delta[mask]
        assert loss[mask] == 2*(n*k-rho[mask]) >= 0
        records.add((k, loss[mask]))
        if n == 4 and mask in (1, 3, 5, 7):
            order.append((E, b, rho[mask], loss[mask], 6*k*(n-k)-loss[mask]))

    assert delta[full] == 2*n*(n-1)
    for i in range(full+1):
        k = i.bit_count()
        assert loss[i] == loss[full ^ i]
        tau = delta[full]-delta[i]-delta[full ^ i]
        assert tau == 6*k*(n-k)-loss[i] >= 0
        for j in range(full+1):
            assert loss[i]+loss[j] >= loss[i | j]+loss[i & j]
            if not i & j:
                h = j.bit_count()
                pair = delta[i | j]-delta[i]-delta[j]
                assert 0 <= pair <= 6*k*h
                assert 2*(6*k*h-pair) == loss[i]+loss[j]-loss[i | j]
    print("n, subsets, ordered pairs, distinct (size,loss)",
          n, 2**n, 4**n, len(records))
    for row in order:
        print("  E, b, rho, loss, tau", *row)


if __name__ == "__main__":
    for n in range(2, 10):
        compare(n)
