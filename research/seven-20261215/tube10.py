"""Exact finite tests for B6-29--31. No topological conclusion from samples."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from sympy import Matrix, Poly, cyclotomic_poly, symbols

if not __debug__:
    raise RuntimeError("The checks require assertions")
t = symbols("t")


def passport(p, v, w):
    assert 2 <= p < v and gcd(p, v) == 1
    base = [(i, j, min((i+1)*v, (j+1)*p) - max(i*v, j*p))
            for i in range(p) for j in range(v)]
    base = [(i, j, d) for i, j, d in base if d > 0]
    assert len(base) == p+v-1
    tree = base.copy()
    for r in range(1, w):
        x, y, s = next(edge for edge in tree if edge[2] == p)
        copy = [(r*p+i, r*v+j, d) for i, j, d in base]
        z, t2, e = next(edge for edge in copy if edge[2] < p)
        tree.remove((x, y, s))
        copy.remove((z, t2, e))
        tree.extend(copy + [(x, y, s-e), (x, t2, e), (z, y, e)])
    assert len(tree) == (p+v)*w-1
    black = [[] for _ in range(p*w)]
    white = [[] for _ in range(v*w)]
    k = 0
    for i, j, d in tree:
        assert d > 0
        black[i].extend(range(k, k+d))
        white[j].extend(reversed(range(k, k+d)))
        k += d
    assert k == p*v*w
    assert all(len(row) == v for row in black)
    assert all(len(row) == p for row in white)

    def rotation(vertices):
        return {a: b for row in vertices for a, b in zip(row, row[1:]+row[:1])}

    a, b = rotation(black), rotation(white)
    seen, stack = set(), [0]
    while stack:
        i = stack.pop()
        if i not in seen:
            seen.add(i)
            stack.extend([a[i], b[i]])
    assert len(seen) == k
    cycles = []
    while seen:
        j = start = next(iter(seen))
        size = 0
        while j in seen:
            seen.remove(j)
            j = a[b[j]]
            size += 1
        assert j == start
        cycles.append(size)
    assert sorted(cycles) == [1]*(k-len(tree)) + [len(tree)]


def power(f, r, cap):
    # f(z)^r through degree cap, f(0)=1, by logarithmic differentiation.
    assert f[0] == 1
    pairs = [(j, x) for j, x in enumerate(f) if j and x]
    a = [Q(1)]
    for k in range(1, cap+1):
        a.append(sum((((r+1)*j-k)*x*a[k-j] for j, x in pairs if j <= k), Q(0))/k)
    return a


def residual(w, b, h):
    # [s^-h] S(t0(s)) = -[t^-1] S'(t) T(t)^(h/u) / h by residues.
    coeff = power(b, Q(2, 3), 2*w)
    puiseux = power(b, Q(h, 3*w), 2*w+h)
    return -sum((2*w-i)*coeff[i]*puiseux[2*w+h-i] for i in range(2*w))/h


def dz_test(w, a):
    u = 3*w
    a = [Q(x) for x in a]
    assert len(a) == 2*w+1
    b = power(a, Q(3, 2), u)
    S = sum(x*t**(2*w-i) for i, x in enumerate(a))
    T = sum(x*t**(u-i) for i, x in enumerate(b))
    diff = Poly(S**3-T**2, t)
    assert diff.degree() == w+1
    nu = diff.LC()/3
    assert Poly(3*T*S.diff(t)-2*S*T.diff(t), t).as_expr() == 3*(1-5*w)*nu
    assert power(b, Q(2, 3), 2*w) == a
    rows = []
    for h in range(1, u):
        base = residual(w, b, h)
        assert base == (nu if h == u-1 else 0)
        row = []
        for j in range(2, u+1):
            # Coefficient weight 2w+h, so exact univariate degree <= floor((2w+h)/j).
            values = [base]
            for i in range(1, (2*w+h)//j + 1):
                shifted = b.copy()
                shifted[j] += i
                values.append(residual(w, shifted, h))
            slope = Q(0)
            for k in range(1, len(values)):
                values = [y-x for x, y in zip(values, values[1:])]
                slope += (-1)**(k+1)*values[0]/k
            row.append(slope)
        rows.append(row)
    det = Matrix(rows).det()
    assert det != 0
    print("DZ", w, "nu", nu, "rank", u-1, "det", det)


def lines(m, p, v):
    # Normalize A=1 by scaling U and Z. A common rotation of all
    # indices scales each column, so fix the first index to zero.
    k, e = v*m, v+p
    assert gcd(2*v+p, k) == 1
    pairs = {((-e*i) % k, (v*i) % k) for i in range(k)}
    assert len(pairs) == len({((2*v+p)*i) % k for i in range(k)}) == k
    cycl = Poly(cyclotomic_poly(k, t), t)
    basis = [Poly(t**j, t).rem(cycl) for j in range(k)]
    for b, c in combinations(range(1, k), 2):
        # det of [slope,intercept,1], reducible only at a common
        # intercept (U=0) or parallel triple (point at infinity).
        det = (basis[v*b % k] - basis[v*c % k]
               + basis[(v*c-e*b) % k] - basis[-e*b % k]
               + basis[-e*c % k] - basis[(v*b-e*c) % k])
        assert det.is_zero == ((v*b % k == v*c % k == 0)
                               or (e*b % k == e*c % k == 0))


def split(m, p, v, chain):
    k = v*m
    D = 6*k
    groups = [set() for _ in range(k)]
    last = None
    for j, w in enumerate(chain):
        if last:
            assert w > last and w % last == 0
        else:
            assert w == 1
        n, N, r = D*w, (D-v)*w, (D-v-p)*w
        exponents = [r]+[n-w//a for a in chain[:j+1]]
        assert 5*k*w < r < N < exponents[1]
        assert sorted(set(exponents)) == exponents and exponents[-1] == n-1
        if last:
            assert [Q(i, n) for i in exponents[:-1]] == previous
        assert 0 < Q((D*last if last else 6)*(n-exponents[-1 if last else 0]), n) < 1
        for idx in range(k*w):
            # q=Q^(1/w), eta=exp(2 pi i idx/(k*w)); within one
            # omega record the phases of the successive nonzero terms.
            sig = tuple(Q((e*idx) % (k*w), k*w) for e in exponents[1:])
            group = groups[idx % k]
            assert sig not in group
            group.add(sig)
        previous, last = [Q(i, n) for i in exponents], w
    assert all(len(group) == sum(chain) for group in groups)


if __name__ == "__main__":
    for p in range(2, 11):
        for v in range(p+1, 16):
            if gcd(p, v) == 1:
                for w in (1, 2, 3, 5, 12, 50):
                    passport(p, v, w)
    print("weighted trees 2 <= p <= 10, p < v <= 15, w=1,2,3,5,12,50")
    dz_test(1, [1, 0, 2])
    dz_test(2, [1, 0, 0, 2, 0])
    dz_test(3, [1, 0, 1, 0, Q(5, 8), 0, Q(3, 32)])
    dz_test(5, [1, 0, 0, 1, 0, 0, Q(5, 12), 0, 0, Q(1, 18), 0])
    for m, p, v in [(m, 2, 3) for m in (3, 5, 7, 9, 11, 13)] + [
            (2, 3, 4), (2, 3, 5), (3, 3, 5), (4, 5, 8), (5, 4, 7)]:
        lines(m, p, v)
        for chain in ([1], [1, 2, 6, 12, 60], [1, 3, 9, 27], [1, 7, 35]):
            split(m, p, v, chain)
    print("line incidence and prefix separation 11 finite samples (no seed assumption)")
