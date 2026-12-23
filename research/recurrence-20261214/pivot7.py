"""Reconstruct (42) and certify a maximal minor of each weighted matrix.

Python 3.12, NumPy 2.3.5. Run without -O. Optional arguments select j's.
No prior code, matrix, polynomial table, or random choices are used.
"""
import hashlib
import math
import os
import sys
from collections import defaultdict

os.environ["OPENBLAS_NUM_THREADS"] = "8"
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

p = 311
assert all(p % k for k in range(2, math.isqrt(p) + 1))


def inv(n):
    assert n % p
    return pow(int(n), -1, p)


# A monomial is the list of exponents in base 128, low digit first.
# At weight <= 64, multiplying monomials is ordinary integer addition.
def weight(key, weights):
    value = 0
    for t in weights:
        value += (key % 128) * t
        key //= 128
    assert key == 0
    return value


def equations(j, root, weights):
    m, n = 2*j+1, 3*j+1
    assert root*root % p == 3*j+3
    q = (6*j*j + 8*j + 2 + j*root) * inv(2*j*(4*j+1)) % p
    one, h, e = {0: 1}, {128**(j-1): 1}, {128**j: 1}

    def combine(terms):
        out = defaultdict(int)
        for t, a, b in terms:
            if t and a and b:
                for x, v in a.items():
                    for y, w in b.items():
                        out[x+y] += t*v*w
        return {x: v % p for x, v in out.items() if v % p}

    def scale(t, a):
        return combine([(t, a, one)])

    def add(a, b, t=1):
        return combine([(1, a, one), (t, b, one)])

    def pairs(k, a, b):
        for i in range(max(0, k-len(b)+1), min(k+1, len(a))):
            yield i, k-i

    b = [scale(-1, h), {}] + [{128**(j-i): 1} for i in range(2, j+1)] + [one]
    v = [b[0], {}] + [scale((3*i-1)*inv(2*i-2), b[i]) for i in range(2, j+2)]
    u = [scale(-1, e)] + [{} for _ in range(m-1)] + [{0: q}]
    assert len(b) == len(v) == j+2 and len(u) == m+1

    def compute():
        # A[k-1] = [w^(k-1)]a', B[k-1] = [w^(k-1)]d'.
        A, B = [], []
        for k in range(1, m+1):
            f = combine((l-2*i, b[i], v[l]) for i, l in pairs(k+1, b, v))
            A.append(scale(inv(3), add(f, u[k], 2*k-1)))
        for k in range(1, n+1):
            f = combine((i-l, b[i], u[l]) for i, l in pairs(k+1, b, u))
            g = combine((1, A[i], v[l]) for i, l in pairs(k, A, v))
            B.append(add(g, f, inv(2)))

        def equation(s):
            f = combine((1, A[i], u[l]) for i, l in pairs(s, A, u))
            g = combine((1, b[i], B[l]) for i, l in pairs(s, b, B))
            out = add(f, g, -1)
            return out if s else add(out, one)
        return equation

    eq = compute()
    assert not eq(2*m-1)
    slopes = []
    for i in range(m-1, 0, -1):
        constant = eq(m-1+i)
        u[i] = one
        delta = add(compute()(m-1+i), constant, -1)
        expected = (2*(i+2*j)*root-3*i+6*j+3) * inv(6*(4*j+1)) % p
        assert delta == {0: expected}
        u[i] = scale(-inv(expected), constant)
        assert all(weight(x, weights) == m-i for x in u[i])
        slopes.append(expected)
        eq = compute()
    assert all(not eq(i) for i in range(m, 2*m))
    test = combine([(1, e, u[1]), (2, e, combine([(1, h, b[2])]))])
    assert add(scale(3, eq(0)), test) == {0: 3}
    rows = {2*m-1-i: eq(i) for i in range(1, m)}
    assert all(weight(x, weights) == t for t, f in rows.items() for x in f)
    print(f"j={j} root={root} q={q} slopes={slopes}", flush=True)
    return rows


def dot(a, b):
    # All inputs are integers in [0,p). Every product and every partial
    # sum is exact in binary64. Only the integer conversion precedes mod p.
    assert a.dtype == b.dtype == np.int64
    assert a.shape[1] == b.shape[0] and a.shape[1]*p*p < 2**53
    return (a.astype(np.float64) @ b.astype(np.float64)).astype(np.int64) % p


def reduce_block(a):
    """Return independent rows R, pivot columns P, free columns F, K, det.

    det = det(a[R,P]) in selection order. The kernel has pivot coordinates
    K times its free coordinates. Recursion removes a top block and solves
    the Schur complement, without expanding the full inverse.
    """
    m, n = a.shape
    if m <= 12 or not n:
        rows, pivots, det = [], [], 1
        for i in range(m):
            nz = np.flatnonzero(a[i])
            if not len(nz):
                continue
            k = int(nz[0])
            value = int(a[i, k])
            rows.append(i)
            pivots.append(k)
            det = det * value % p
            normal = (a[i] * inv(value)) % p
            a -= a[:, k, None] * normal
            a %= p
            a[i] = normal
        free = np.ones(n, dtype=bool)
        free[pivots] = False
        free = np.flatnonzero(free)
        return (np.array(rows, dtype=int), np.array(pivots, dtype=int),
                free, -a[np.ix_(rows, free)] % p, det)
    cut = m//2
    r, c, f, k, d = reduce_block(a[:cut])
    tail = a[cut:]
    reduced = (tail[:, f] + dot(tail[:, c], k)) % p
    rr, cc, ff, kk, dd = reduce_block(reduced)
    merged = (k[:, ff] + dot(k[:, cc], kk)) % p
    return (np.r_[r, rr+cut], np.r_[c, f[cc]], f[ff],
            np.vstack((merged, kk)), d*dd % p)


def certify(j, root, D, report=False):
    m = 2*j+1
    weights = (*range(1, j), j+1, m)
    assert 1 <= j <= 8 and 0 < D < 128
    eqs = equations(j, root, weights)
    # 'plain' lists monomials NOT divisible by the first variable x.
    plain = [[0]] + [[] for _ in range(D)]
    for i, w in enumerate(weights[1:], 1):
        for d in range(w, D+1):
            plain[d].extend(t+128**i for t in plain[d-w])
    # Independent count of all columns by weighted generating series.
    total = [1] + [0]*D
    for w in weights:
        for d in range(w, D+1):
            total[d] += total[d-w]
    columns, pivots, selected, nrows, det = [], [], [], 0, 1
    Z = np.empty((0, 0), dtype=np.int64)
    for d in range(D % weights[0], D+1, weights[0]):
        old, nullity = Z.shape
        columns = [x+1 for x in columns] + sorted(plain[d])
        pos = {x: k for k, x in enumerate(columns)}
        assert len(pos) == len(columns) == total[d]
        extra = len(columns)-old
        # New rows are E_i times monomials without x.
        rows = [(f, y) for t, f in eqs.items() if d >= t for y in sorted(plain[d-t])]
        a = np.zeros((len(rows), nullity+extra), dtype=np.int64)
        if nullity:
            left = np.zeros((len(rows), old), dtype=np.int64)
        for i, (f, y) in enumerate(rows):
            for x, v in f.items():
                k = pos[x+y]
                if k >= old:
                    a[i, nullity+k-old] = v
                elif nullity:
                    left[i, k] = v
        if nullity:
            a[:, :nullity] = dot(left, Z)
            del left
        active = np.flatnonzero(np.any(Z, axis=1)) if nullity else []
        if d == D:
            assert all(weight(x, weights) == d for x in columns)
        # Coordinates for the reduced block: old free columns, then new ones.
        if not old:
            free = np.empty(0, dtype=int)
        indices = np.r_[free, np.arange(old, len(columns))]
        r, c, f, k, v = reduce_block(a)
        selected.extend((r+nrows).tolist())
        pivots.extend(indices[c].tolist())
        free = indices[f]
        nrows += len(rows)
        det = det*v % p
        assert len(selected) + len(free) == len(columns)
        assert nrows == sum(total[d-t] for t in eqs if t <= d)
        if report or d == D or d == 3*m:
            print(f"  D={d} rows={nrows} cols={len(columns)} rank={len(selected)} "
                  f"null={len(free)} det={det}", flush=True)
        if d == D or (j == 8 and d >= 61 and not len(free)):
            D = d
            break
        transform = np.zeros((nullity+extra, len(f)), dtype=np.int64)
        transform[c] = k
        transform[f, np.arange(len(f))] = 1
        Z2 = np.zeros((len(columns), len(f)), dtype=np.int64)
        if nullity and len(f):
            Z2[active] = dot(Z[active], transform[:nullity])
        Z2[old:] = transform[nullity:]
        Z = Z2
    if D % m == 0:
        target = pos[(D//m)*128**j]
    else:
        assert j == 8
        assert eqs[m].get(128**j,0) != 0
        bad = [t for t in weights[:-1] if all((D-k*m)%t for k in range(D//m+1))]
        reach = {0}
        for i in range(1,m+1):
            if any(i-t in reach for t in bad):
                reach.add(i)
        assert m not in reach
        print(f"  missing pure mixed weights: {bad}, coefficient of e: {eqs[m][128**j]}")
        target = -1
    assert len(set(selected)) == len(selected) == len(set(pivots)) == len(pivots)
    assert det % p
    digest = hashlib.sha256(np.array([selected, pivots], dtype="<u4").tobytes()).hexdigest()
    print(f"  target={target} sha256={digest}", flush=True)
    return len(columns)-len(selected), det, target, digest


if __name__ == "__main__":
    print(f"p={p} Python {sys.version.split()[0]} NumPy {np.__version__}")
    for j in map(int, sys.argv[1:] or range(1, 8)):
        D = [0, 6, 20, 21, 27, 33, 52, 60, 64][j]
        roots = [x for x in range(p) if (x*x-3*j-3) % p == 0]
        assert len(roots) == 2
        if math.isqrt(3*j+3)**2 != 3*j+3:
            roots = roots[:1]
        for root in roots:
            assert certify(j, root, D, bool(os.getenv("DETAIL")))[0] == 0
