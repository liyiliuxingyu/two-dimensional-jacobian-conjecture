"""Exact checks for the intermediate-surface example and block index formula."""
from itertools import permutations, product
import sympy as sp


def cycles(p):
    seen = set()
    result = []
    for start in range(len(p)):
        if start in seen:
            continue
        current = start
        orbit = []
        while current not in seen:
            seen.add(current)
            orbit.append(current)
            current = p[current]
        assert current == start
        result.append(orbit)
    return result


def check_blocks(k, b):
    checked = 0
    for q in permutations(range(k)):
        for fiber_maps in product(permutations(range(b)), repeat=k):
            perm = [b*q[j] + fiber_maps[j][i] for j in range(k) for i in range(b)]
            block_cycles = cycles(q)
            expected = b*(k-len(block_cycles))
            for orbit in block_cycles:
                sigma = list(range(b))
                for block in orbit:
                    sigma = [fiber_maps[block][h] for h in sigma]
                expected += b-len(cycles(sigma))
            assert expected == k*b-len(cycles(perm))
            assert sum(i != v for i, v in enumerate(perm)) >= b*sum(j != v for j, v in enumerate(q))
            checked += 1
    return checked


def check_surface():
    a, b, v, x, y, m = sp.symbols('a b v x y m', positive=True, integer=True)
    u, z, w = a**m, b**m, a*b
    target_x = u+z**2
    assert sp.simplify(u*z-w**m) == 0
    assert sp.simplify(z**3-target_x*z+w**m) == 0
    jac = sp.Matrix([target_x, w]).jacobian((a,b)).det()
    assert sp.simplify(jac - m*(u-2*z**2)) == 0
    cubic = v**3-x*v+y**m
    assert sp.expand(sp.discriminant(cubic, v) - (4*x**3-27*y**(2*m))) == 0


if __name__ == '__main__':
    check_surface()
    for k, b in [(2, 2), (3, 2), (2, 3), (4, 2), (3, 3)]:
        print(k, b, check_blocks(k,b))
    print("Verified quotient-surface identities and all listed block permutations.")
