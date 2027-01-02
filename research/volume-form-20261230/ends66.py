"""Endpoint forms and possible integer degrees, with exact coefficients."""
from fractions import Fraction as F

from sympy import cancel, diff, residue, symbols

u, t, z, beta, c, xi, eta = symbols("u t z beta c xi eta")


def det(f, g):
    return diff(f, xi)*diff(g, eta)-diff(f, eta)*diff(g, xi)


def residues():
    for l in range(1, 8):
        # u may include a nonconstant unit. The last term is an exact derivative.
        U = t**l*(1+2*t)/z
        W = (t+c)*U**2+beta*U
        Q = 1/U
        r0 = residue(cancel(W*diff(Q, t)), t, 0)
        r1 = residue(cancel(W*Q*diff(Q, t)), t, 0)
        assert cancel(r0+l*beta) == cancel(r1+l*c) == 0
        U, S, f = xi**l, eta**l, xi*eta
        W = f*U**2+beta*U
        Q = 1/U
        assert cancel(Q*det(W, Q)-l) == 0
        assert cancel(-det(S, f)/S-l) == 0
        if l > 1:
            for p in [W, f*U+beta, f, S]:
                for v in (xi, eta):
                    assert diff(p, v).subs({xi: 0, eta: 0}) == 0
    print("local residues and node pullbacks 1..7: passed")


def grid():
    balance = 0
    for a in range(1, 21):
        m = 2*a+1
        for j in range(10):
            for b, n, d in ((a, 1+m*j, a*j), (-2, a+m*j, -2*j-2)):
                assert m*(d+1) == 1+b*(n+1)
                possible = set()
                for s in range(1, m+1):
                    ratio = (F(1, s)-d-1)/(n+1)
                    value = s*(b+m*ratio)
                    assert value == F(m-s, n+1)
                    if value.denominator == 1:
                        possible.add(s)
                if b == -2 and j == 0:
                    assert possible == {a, m}
                if j > 0:
                    assert possible == {m}
                balance += 1
    excluded = 0
    for a in range(2, 81):
        for k in range(2, a+1):
            if a % k:
                continue
            for j in range(1, 15):
                r = F((2*a+1)*j, k)-2
                if a*r <= 1:
                    continue
                assert 2+F(k, a)-(k-1)*r <= 0
                excluded += 1
    print("balances", balance, "above threshold ruled out", excluded)


if __name__ == "__main__":
    residues()
    grid()
    print("Exact endpoint checks passed.")
