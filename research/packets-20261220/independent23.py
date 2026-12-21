"""Alternative finite check for G427-429, written in integers.
Generate the pole multiset by successive D. Compute all gaps at phi
directly and use finite differences at 64 for the infinite tail.
No import from envelope23 for the search.
"""
from math import gcd
from pathlib import Path
from collections import Counter
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")


def all_profiles(k):
    def extend(pool):
        left = k-len(pool)
        if not left:
            yield pool
            return
        x = sum(d for d, r in pool)
        for d in range(pool[-1][0] if pool else 1, 1+(199-x)//left):
            r, residue = divmod(d+sum(m*n for m, n in pool), x+1)
            if residue == 0 and (not pool or r >= pool[-1][1]):
                yield from extend(pool+[(d, r)])
    yield from extend([])


def integer_stage(k):
    for pool in all_profiles(k):
        x = sum(d for d, r in pool)
        Q = sum(d*r for d, r in pool)
        P = 1+x
        W = x*x+sum(d*(1+2*(k-1-i)) for i, (d, r) in enumerate(pool))
        Y = x*P
        w = 1+(Q-2)//P
        for C, pq, S in [(1, 6, 5), (3, 10, 7), (5, 14, 9),
                         (7, 18, 11), (5, 12, 7), (7, 15, 8), (8, 0, 0)]:
            # upper is (a*phi+b)/c
            if pq:
                a = 2*pq*P*Q
                b = 2*pq*P*((2*k+1)*w-1)
                c = 2*Q*S-1+2*pq*w*P
            else:
                a, b, c = Q, (2*k+1)*w-1, w

            def gap(t, n, den):
                return ((C*t+1)*t*x*x*Y*den**2 -
                        (n-den)*(k*Y*(n-4*den)-W*(n-2*P*den)))

            u, v, z = (gap(phi, a*phi+b, c) for phi in (64, 65, 66))
            assert u > 0 and v-u > 0 and z-2*v+u > 0
            for phi in range(2, 64):
                M = (a*phi+b-1)//c
                if M >= 2*k+1 and gap(phi, M, 1) <= 0:
                    assert C == 1
                    yield tuple(pool), phi, M


def cost_lower(B, delta, ell, T):
    # Count a complete orbit by the maximum possible degree of the face.
    den = B*(ell-1)
    num = delta*ell
    costs = [1]
    a = 1
    while a*num < 2*den:
        if a*num >= den:
            if a*num == den:
                slots = ell//a
            else:
                top = (B*a*num - 2*ell*den)//(ell*(a*num-den))
                slots = 0
                for cnt in range(1, T+1):
                    if cnt*a <= top and (cnt*a == 1 or 2*cnt*a <= top):
                        slots = cnt
            costs.extend([a]*slots)
        a += 1
    return sum((costs+[a]*T)[:T])


def final_rows():
    records = []
    for k in (2, 3, 4):
        pool = list(integer_stage(k))
        print("profiles", k, sum(1 for _ in all_profiles(k)), "remaining", len(pool))
        for pairs, phi, maxM in pool:
            ds = tuple(d for d, r in pairs)
            rs = tuple(r for d, r in pairs)
            P = 1+sum(ds)
            Q = sum(d*r for d, r in pairs)
            B, delta = Q*phi, P*phi
            for b in range(2, phi+1):
                if phi % b:
                    continue
                g = phi//b
                for v in range(1, b):
                    ell = g*v*Q
                    for T in range(1, maxM-2*k+1):
                        M = T+2*k
                        if M < g*P:
                            continue
                        # exact matrix quadratic forms on 1 and D
                        den = g*P*(P-1)
                        w = (M-1)*(M-2*P)
                        def entry(i, j):
                            r = ((b*b+v*(b-gcd(b, v)))*den+(w+den)*v)
                            diag = den*(M-1)*(M-4) if i == j else 0
                            return (diag-r*g*g*ds[i]*ds[j]-w*g*min(ds[i], ds[j]))
                        if any(sum(y[i]*y[j]*entry(i, j)
                                   for i in range(k) for j in range(k)) < 0
                               for y in [ds, [1]*k]):
                            continue
                        lo = cost_lower(B, delta, ell, T)
                        hi = B-1
                        for lhs, fac in [((5*B-1)*M, 6*delta),
                                         ((5*B-6)*(B-1)*M, 6*delta*(B-2))]:
                            hi = min(hi, (fac*B-lhs-1)//fac)
                        if lo <= hi:
                            records.append((rs, B, delta, T, M, ell, lo, hi))
    return records


if __name__ == "__main__":
    verify = final_rows()
    import envelope23
    assert len(verify) == 8 and sorted(verify) == sorted(envelope23.narrowed())
    print("independent full rows", len(verify), "exact match")
    targets = envelope23.targets(verify)
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ramification-20261220"))
    import checkpath22
    from polygon22 import polygon
    assert 0 < len(targets) == 23 and max(t[-1] for t in targets) <= checkpath22.cap
    assert polygon(49, 28, 0, 4) == {(14, 4), (20, 10)}
    assert (14, 4) in checkpath22.chain(49, 28, 4)
    positive = 0
    for B, A, ell in sorted({r[:3] for r in targets}):
        assert A > B > ell >= 2
        need = {r[3:] for r in targets if r[:3] == (B, A, ell)}
        loose = checkpath22.chain(x=A, y=B, required=ell)
        tight = polygon(a=A, n=B, first=ell)
        assert {t for t in tight if t[1] <= checkpath22.cap} <= loose
        assert not (tight & need or loose & need)
        positive += len(loose)
        print(B, A, ell, "needed", sorted(need), "possible", len(tight), len(loose))
    assert positive
    print("no target attained", len(targets))
