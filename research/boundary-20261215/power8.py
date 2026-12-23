"""A66. Degree-by-degree quotient for the reduced system, after A47.
Execute with assertions. Kernels and pivot rows are rebuilt from scratch.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "10"
import sys
import hashlib
import numpy as np
from residual8 import equations, weight

if not __debug__:
    raise RuntimeError("Enable assertions")


def inv(n):
    return pow(int(n),-1,p)


def dot(a, b):
    # All inputs are integers in [0,p). Every product and every partial
    # sum is exact in binary32. Only the integer conversion precedes mod p.
    assert a.dtype == b.dtype == np.int32
    assert a.shape[1] == b.shape[0]
    limit = (2**24-1)//(p*p)
    out = np.zeros((len(a),b.shape[1]),dtype=np.int32)
    for i in range(0,a.shape[1],limit):
        x=a[:,i:i+limit].astype(np.float32)
        y=b[i:i+limit,:].astype(np.float32)
        assert x.shape[1]*p*p < 2**24
        out += (x @ y).astype(np.int32)
        out %= p
    return out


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


def certify(s, D):
    global p
    p, weights, eqs = equations(10,s)
    assert p == 37 and D%weights[0] == 0 and D < 128
    print("s",s,"weights",weights,"terms",sum(map(len,eqs.values())),flush=True)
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
    Z = np.empty((0, 0), dtype=np.int32)
    for d in range(D % weights[0], D+1, weights[0]):
        old, nullity = Z.shape
        columns = [x+1 for x in columns] + sorted(plain[d])
        pos = {x: k for k, x in enumerate(columns)}
        assert len(pos) == len(columns) == total[d]
        extra = len(columns)-old
        # New rows are E_i times monomials without x.
        rows = [(f, y) for t, f in eqs.items() if d >= t for y in sorted(plain[d-t])]
        a = np.zeros((len(rows), nullity+extra), dtype=np.int32)
        if nullity:
            left = np.zeros((len(rows), old), dtype=np.int32)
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
        if d>=40:
            print(f"  D={d} rows={nrows} cols={len(columns)} null={len(free)}",flush=True)
        transform = np.zeros((nullity+extra, len(f)), dtype=np.int32)
        transform[c] = k
        transform[f, np.arange(len(f))] = 1
        Z2 = np.zeros((len(columns), len(f)), dtype=np.int32)
        if nullity and len(f):
            Z2[active] = dot(Z[active], transform[:nullity])
        Z2[old:] = transform[nullity:]
        Z = Z2
        if d >= 40 and not Z[0].any():
            assert columns[0] == d//weights[0]
            assert len(set(selected))==len(selected)==len(set(pivots))==len(pivots)
            assert det%p
            digest = hashlib.sha256(np.array([selected,pivots],dtype="<u4").tobytes()).hexdigest()
            print("vanishing power",columns[0],"det",det,"sha256",digest,flush=True)
            return
    raise ArithmeticError("No power certified at the tested weights")


if __name__=="__main__":
    for s in map(int,sys.argv[1:] or [6,7,8]):
        certify(s, {6:76,7:81,8:84,9:84}[s])
