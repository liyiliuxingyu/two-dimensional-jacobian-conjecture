"""G426-429. Exact, unbounded input reduction for 2..4 double axes.
No hypothesis of equal pole orders, equal image degrees or a unique image.
The integers in this file are necessary data; no map is constructed.
"""
from collections import Counter
from fractions import Fraction as Fr
from functools import cache
from math import ceil, gcd
from sympy import Poly, expand, symbols

if not __debug__:
    raise RuntimeError("Enable assertions")


def shifts():
    y, z = symbols("y z")
    x, phi = y+200, z+2
    for tag, C, a, b in [("3 2", 1, 12*x, 22*x-13),
                         ("5 2", 3, 20*x, 34*x-21),
                         ("7 2", 5, 28*x, 46*x-29),
                         ("4 3", 5, 24*x, 38*x-25),
                         ("other", 7, x, x-1)]:
        m = a*(phi*(x+1)+9)
        gap = expand((C*phi**2+phi)*x*x*b*b-(m-b)*(3*m+(2*x-8)*b))
        d = Poly(gap, y, z)
        assert len(d.terms()) == 15 and min(d.coeffs()) > 0 and d.nth(0, 0) > 0
        print("shift", tag, "min", min(d.coeffs()), "constant", d.nth(0, 0))


def orders(k, cap=199):
    # Each occurrence of the same pole order adds the same D.
    def walk(left, r, x, Q, ds, rs):
        if left == 0:
            yield x, Q, ds, rs
            return
        d = ds[-1] if ds else 0
        last = r+((cap-x)//left-d)//(x+1)
        for R in range(max(1, r), last+1):
            D = d+(R-r)*(x+1)
            assert D == R*(x+1)-Q
            yield from walk(left-1, R, x+D, Q+R*D, ds+(D,), rs+(R,))
    yield from walk(k, 0, 0, 0, (), ())


def candidates(k, verbose=False):
    seen = tested = passed = 0
    counts = Counter()
    for x, Q, ds, rs in orders(k):
        seen += 1
        P = x+1
        a = Fr(x*x+sum(min(i, j) for i in ds for j in ds), x*P)
        r, t = k-a, 2*a*P-4*k
        assert r > 0 and r*(2*k)+t >= 0
        L = ceil(Fr(Q-1, P))
        # p=0 is a sentinel: use C>=8 and T bounded by its weight.
        for p, q in [(3, 2), (5, 2), (7, 2), (9, 2), (4, 3), (5, 3), (0, 8)]:
            C = p*q-p-q if p else q
            w = Fr(P*L, Q)
            c = Fr(p*q, p+q-Fr(1, 2*Q)+p*q*w) if p else 1/w
            u, v = c*P, c*Fr(((2*k+1)*L-1)*P, Q)
            # Difference at the real upper bound U=u*phi+v.
            a2 = C*x*x-r*u*u
            a1 = x*x-u*((2*v-1)*r+t)
            a0 = -(v-1)*(r*v+t)
            assert a2 > 0, (rs, p, q, a2)
            phi = 2
            while True:
                gap = (a2*phi+a1)*phi+a0
                if gap > 0 and 2*a2*phi+a1 >= 0:
                    break
                if gap <= 0:
                    tested += 1
                    M = ceil(u*phi+v)-1
                    if M >= 2*k+1 and (M-1)*(r*M+t) >= (C*phi**2+phi)*x*x:
                        counts[p, q] += 1
                        passed += 1
                        assert (p, q) == (3, 2)
                        yield x, Q, ds, rs, phi, M
                phi += 1
    if verbose:
        print("k", k, "order rows", seen, "real", tested,
              "integer", passed, "profiles", sorted(counts.items()))


def pole_cost(T, lam, ell, B):
    # At most one zero truncation. Reserve cost 1 for it even if absent.
    high = ceil(2/lam)
    result = 1
    remaining = T-1
    for a in range(ceil(1/lam), high):
        # All nonzero truncations of this weight have just one term.
        if a*lam == 1:
            bound = ell//a
        else:
            D = Fr(B, ell)+(Fr(B, ell)-2)/(a*lam-1)
            bound = max(0, min(D//a, max(1, D//2)//a))
        selected = min(bound, remaining)
        result += a*selected
        remaining -= selected
    return result+high*remaining


def indicator(ds, v, b, g, gamma, M, ys):
    linear = sum(i*y for i, y in zip(ds, ys))
    kernel = sum(min(i, j)*y*z for i, y in zip(ds, ys) for j, z in zip(ds, ys))
    c = b*b+v*(b-gcd(b, v))+gamma*v
    return ((M-1)*(M-4)*sum(y*y for y in ys)
            >= c*(g*linear)**2+(gamma-1)*g*kernel)


@cache
def narrowed(verbose=False):
    output = []
    tested = 0
    for k in range(2, 5):
        for x, Q, ds, rs, phi, upper in candidates(k, verbose):
            P = x+1
            B, delta = phi*Q, phi*P
            for g in range(1, phi):
                if phi % g:
                    continue
                b = phi//g
                for v in range(1, b):
                    ell = v*g*Q
                    lam = Fr(delta*ell, B*(ell-1))
                    L = ceil(1/lam)
                    for M in range(max(2*k+1, g*P), upper+1):
                        T = M-2*k
                        lo = (T-1)*L+1
                        high = B-1-(5*B-1)*M//(6*delta)
                        if lo > high:
                            break
                        if M*(5*(B-1)-1)*(B-1) >= 6*delta*(B-2)*(B-lo):
                            continue
                        gamma = 1+Fr((M-1)*(M-2*P), g*P*(P-1))
                        assert gamma >= 0
                        if not all(indicator(ds, v, b, g, gamma, M, u)
                                   for u in ((1,)*k, ds)):
                            continue
                        tested += 1
                        lo = pole_cost(T, lam, ell, B)
                        high = min(high, B-1-M*(5*(B-1)-1)*(B-1)//(6*delta*(B-2)))
                        if lo <= high:
                            output.append((rs, B, delta, T, M, ell, lo, high))
    if verbose:
        print("before single pole bound", tested, "after", len(output))
        print("orders B delta T M ell min_S max_S")
        for row in output:
            print(*row)
    return tuple(output)


def targets(records):
    return sorted((B, B+d*delta, ell, B-S, d*M)
                  for rs, B, delta, T, M, ell, lo, high in records
                  for S in range(lo, high+1)
                  for d in range(1, S//T+1))


if __name__ == "__main__":
    shifts()
    final = targets(narrowed(True))
    print(len(final), "five-tuples", len({r[:3] for r in final}), "starting triples")
    print(*final, sep="\n")
