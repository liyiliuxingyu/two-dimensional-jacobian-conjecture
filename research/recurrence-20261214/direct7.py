"""Cross-check A45-48 with direct differential and full-matrix calculations.

Python 3.12, SymPy 1.14, NumPy 2.3.5. Keep assertions enabled.
Expected determinants and digests are used only after computing each full minor.
"""
import hashlib
import struct

import numpy as np
from sympy.polys.domains import GF
from sympy.polys.rings import ring

if not __debug__:
    raise RuntimeError("Enable assertions")

P = 311
# (j, rho) -> (D, determinant in selected order, SHA-256 of both index lists)
EXPECTED = {
    (1, 95): (6, 283, "7605713c8dae56537c6f3beb182bfc4efa2ae399d80004a20a45425fd1b25762"),
    (2, 3): (20, 265, "31b38217861e0d77e13e904e8c78e83d80da8ad49d74f647ee1aa269c8469c9f"),
    (2, -3): (20, 27, "90321e778327b0b3b7169df7091bb8ede9cd1eb602a71563311f46129f670e42"),
    (3, 50): (21, 166, "151444790c17cf715ce0e093790c1f2e68b32540c2e8eafe0268ae647936e204"),
    (4, 126): (27, 45, "f2ed93e0deb919e82923264248e331f300fb5fe05d10bba5adb8697f4822b03b"),
    (5, 113): (33, 20, "020aacf5d0852f141611eee7c942f21ff351760e9f9a86632173f9d97c35239e"),
}


def differential(j, rho):
    """Compute A and B directly by differentiation and exact division in GF(P)[w,...]."""
    names = ["w"] + [f"b{i}" for i in range(j, 1, -1)] + ["h", "e"]
    R, w, *variables = ring(names, GF(P))
    h, e = variables[-2:]
    m = 2*j+1
    b = -h + w**(j+1) + sum(v*w**k for k, v in enumerate(reversed(variables[:-2]), 2))
    v = -h + sum(b.coeff_wrt(w, k)*w**k*(3*k-1)*pow(2*k-2, -1, P)
                 for k in range(2, j+2))
    assert 3*w*b.diff(w)-b+2*v-2*w*v.diff(w) == -h
    assert (rho*rho-3*j-3) % P == 0
    top = ((j+1)*pow(2, -1, P) + rho*pow(6, -1, P)) % P
    q = (3*top + (j+1)*(3*j+2)*pow(2*j, -1, P))*pow(4*j+1, -1, P) % P
    u = q*w**m-e

    def evaluate(u):
        A = (-e-2*b.diff(w)*v-u+b*v.diff(w)+2*w*u.diff(w)).exquo(3*w)
        C = 2*A*v+b.diff(w)*u-b*u.diff(w)
        B = (C-C.coeff_wrt(w, 0)).exquo(2*w)
        return A*u-b*B+1

    E = evaluate(u)
    assert E.degree(w) < 2*m-1
    for i in reversed(range(1, m)):
        t = m-1+i
        F = E.coeff_wrt(w, t)
        slope = evaluate(u+w**i).coeff_wrt(w, t)-F
        assert slope and slope.is_ground
        u -= w**i*F.exquo(slope)
        E = evaluate(u)
        assert E.degree(w) < t
    assert 3*E.coeff_wrt(w, 0) == 3-e*(u.coeff_wrt(w, 1)+2*h*b.coeff_wrt(w, 2))
    assert 6*E.coeff_wrt(w, m-1).diff(e) == R(-rho)
    return [{k[1:]: int(c) for k, c in E.coeff_wrt(w, i).to_dict().items()}
            for i in range(1, m)]


def exponents(d, weights):
    """Generate tuples of weight d by prescribing one exponent at a time."""
    if d < 0:
        return
    if not weights:
        if d == 0:
            yield ()
        return
    for i in range(1+d//weights[0]):
        for rest in exponents(d-i*weights[0], weights[1:]):
            yield (i,)+rest


def direct_minor(polys, weights, D):
    """No incremental weights, kernel updates, floating-point arithmetic, or blocks."""
    m = weights[-1]
    columns = sorted(exponents(D, weights), key=lambda a: (-a[0], a[::-1]))
    rows = sorted(((s, y) for s in range(1, m) for y in exponents(D-2*m+1+s, weights)),
                  key=lambda t: (-t[1][0], t[0], t[1][::-1]))
    pos = {a: i for i, a in enumerate(columns)}
    assert len(pos) == len(columns) and D % m == 0
    target = pos[(0,)*(len(weights)-1)+(D//m,)]
    A = np.zeros((len(rows), len(columns)), dtype=np.int64)
    for i, (s, y) in enumerate(rows):
        for x, c in polys[s-1].items():
            A[i, pos[tuple(a+b for a, b in zip(y, x))]] = c

    selected, pivots, det = [], [], 1
    for i in range(len(A)):
        ind = np.flatnonzero(A[i])
        if not len(ind):
            continue
        k = int(ind[0])
        a = int(A[i, k])
        det = det*a % P
        selected.append(i)
        pivots.append(k)
        r = np.flatnonzero(A[i+1:, k])+i+1
        if len(r):
            factor = A[r, k, None]*pow(a, -1, P) % P
            A[r] = (A[r]-factor*A[i]) % P
    assert len(selected) == len(columns) == len(set(pivots))
    data = struct.pack(f"<{len(selected)+len(pivots)}I", *(selected+pivots))
    digest = hashlib.sha256(data).hexdigest()
    print(f"  direct D={D} shape={A.shape} rank={len(selected)} det={det} "
          f"target={target} sha256={digest}", flush=True)
    return det, digest


def compare(j, rho):
    weights = tuple(range(1, j))+(j+1, 2*j+1)
    polys = differential(j, rho)
    if j <= 5:
        D, det, digest = EXPECTED[j, rho]
        assert direct_minor(polys, weights, D) == (det, digest)

    # Only the final comparison uses pivot7. No pivots or rows from that
    # script enter the full forward elimination above.
    import pivot7
    assert P == pivot7.p
    expected = pivot7.equations(j, rho % P, weights)
    encoded = {4*j+1-i: {sum(t*128**k for k, t in enumerate(a)): c for a, c in f.items()}
               for i, f in enumerate(polys, 1)}
    assert encoded == expected
    print(f"  direct j={j} rho={rho} equations={len(polys)} "
          f"terms={sum(len(f) for f in polys)} coefficient match", flush=True)


if __name__ == "__main__":
    for j, rho in [*EXPECTED, (6, 79), (7, 121), (8, 75)]:
        compare(j, rho)
