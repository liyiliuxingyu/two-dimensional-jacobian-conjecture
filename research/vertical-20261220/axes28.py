"""Exact coefficients and necessary intersection identities for G548--550."""
from fractions import Fraction as F
from math import comb, factorial, gcd, prod
import sympy as sp


def diagonal():
    valid = missing = denominators = 0
    for l in range(1, 10):
        for N in range(1, 14):
            j = l * N - 1
            if not j:
                continue
            for v in range(1, 13):
                h = l * v
                slopes = [(j + 1) * t - h for t in range(h + 1)]
                assert (0 in slopes) == (v % N == 0)
                assert gcd(N, v) == gcd(N, v * j)
                assert (h + j * h) // l == N * h
                for mult in (1, 2):
                    for f, g, a in ((v, v * j, mult), (v * j, v, mult * j)):
                        assert min(f, g) * l == h
                        assert h * a == l * mult * f
                if v % N == 0:
                    missing += 1
                    continue
                assert j + 1 >= 2 * l
                vals = [F((-1)**t * comb(h, t), z) for t, z in enumerate(slopes)]
                pred = F(factorial(h) * (j + 1)**h, prod(slopes))
                assert sum(vals) == pred and pred != 0
                denominators += len(vals)
                valid += 1
    print("G548 forbidden, allowed, integrated coefficients", missing, valid, denominators)


def odd():
    resonant = odd_degree = consistent = 0
    z = sp.Symbol("z")
    for k in range(3, 16, 2):
        for f in range(1, 10):
            n = k * f
            for t in range(1, 14):
                D = k * t - 1
                p = [F(1), F(0)]
                for j in range(2, n + 1):
                    p.append(F((D + 1) * (j - 2) - D * n, (D + 1) * j) * p[-2])
                ok = n % 2 == 0 and (D * f) % (2 * t) != 0
                assert bool(p[n]) == ok
                if n % 2:
                    odd_degree += 1
                elif not ok:
                    resonant += 1
                else:
                    consistent += 1
                    if n < 23:
                        P = sp.Poly.from_list(list(reversed(p[:n+1])), z, domain=sp.QQ)
                        Q = sp.Poly((D+1)*(z*z-1), z)*P.diff() - sp.Poly(n*D*z, z)*P
                        assert Q == sp.Poly(n*p[n]*z**(n+1), z, domain=sp.QQ)
    print("G549 A=0 odd degree, even resonance, formal pass", odd_degree, resonant, consistent)


def masses():
    checked = two = 0
    for a in range(1, 36):
        for r in range(1, 91):
            total = (2*a+1)*r + 1
            assert a*r + (a+1)*r + 1 == total
            assert total % a == (r+1) % a
            for u in range(a):
                l = a - u
                assert 2*l*r+(2*u+1)*r+1 == total
                g = gcd(2*u+1, 2*l)
                assert l*((2*u+1)//g) - u*(2*l//g) == l//g
                checked += 1
                if 2*l*r % 2 == 0 and total % 2 == 0 and a == 1:
                    assert l//g == 1
                    two += 1
    print("G550--551 allocations and spurious lambda=2 at a=1", checked, two)


if __name__ == "__main__":
    diagonal()
    odd()
    masses()
