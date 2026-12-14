"""C8 finite jet equations over QQ. This is not a global Jacobian test.

The inputs are exact rational Taylor coefficients H[j]; omitted terms are zero
up to the cutoff. Terms past the cutoff may be arbitrary. The caller supplies
the branch order and is responsible for primitivity of the full series.
"""
import sympy as sp

if not __debug__:
    raise RuntimeError("Assertions are required")


def system(r, m, e, H, ell=1, character=0):
    """Equations over the algebraic closure, with an auxiliary inverse.

    A cyclic character is optional. This implementation makes no assumptions
    about the Newton polygon. It intentionally uses the full C8 rectangle.
    """
    assert r >= 2 and m >= 1 and e >= 2 and m % ell == 0
    assert sp.gcd(ell, character) == 1
    assert all(isinstance(j, int) and sp.sympify(h).is_Rational for j, h in H.items())
    H = {j: sp.Rational(h) for j, h in H.items() if h}
    b = min(H)
    assert b > r and b % r
    M, n = r*m, e-1
    cutoff = n*M+1
    width = cutoff-m*b
    x = {(i, j): sp.Symbol(f'f{i}_{j}')
         for i in range(1, e) for j in range(width+1)
         if (i+character*j) % ell == 0}
    # Sparse powers of f-y^M in (z,y), pruned by C8.
    power, q = {(0, 0): sp.Integer(1)}, {}
    for a in range(1, e+1):
        nxt = {}
        for (i, j), v in power.items():
            for (u, w), h in x.items():
                if i+u <= e and j+w <= width:
                    key = i+u, j+w
                    nxt[key] = nxt.get(key, 0)+v*h
        power = nxt
        for k, h in H.items():
            if k*m > cutoff:
                continue
            scale = h*sp.binomial(sp.Rational(k, r), a)
            for (i, j), v in power.items():
                vexp = m*k-a*M+j
                if vexp <= (1-M if i == e else -1):
                    key = i, vexp
                    q[key] = q.get(key, 0)+scale*v
    inv = sp.Symbol("inv")
    lead = q.pop((e, 1-M), sp.Integer(0))
    equations = [sp.expand(v) for v in q.values() if v != 0] + [sp.expand(inv*lead-1)]
    return equations, [inv, *x.values()]


def possible(*args, **kwargs):
    eqs, x = system(*args, **kwargs)
    # Unused variables are free. Keep inv to handle a constant equation -1.
    used = set().union(*(f.free_symbols for f in eqs)) | {x[0]}
    gb = sp.groebner(eqs, *(v for v in x if v in used), order="grevlex", domain=sp.QQ)
    return not gb.contains(sp.Integer(1))


if __name__ == "__main__":
    cases = [
        (2, 1, 2, {3: 1}, True),
        (2, 1, 2, {5: 1}, False),
        (2, 1, 3, {3: 1}, False),
        (2, 2, 3, {3: 1}, True),
        (3, 1, 3, {4: 1, 5: 2}, True),
        (3, 1, 3, {5: 1}, False),
        (3, 2, 3, {5: 1}, True),
        (4, 1, 3, {6: 1, 7: 3, 9: -1}, True),
    ]
    for r, m, e, H, expected in cases:
        got = possible(r, m, e, H)
        print("C8", r, m, e, H, got, flush=True)
        assert got == expected
    assert possible(2, 2, 3, {3: 1}, ell=2, character=1)
    assert not possible(2, 2, 2, {3: 1}, ell=2, character=1)
    print("C8: eight ordinary and two equivariant Groebner checks passed.")
