"""Finite arithmetic cross-checks for A29--A31. No existence test for Keller maps."""
from fractions import Fraction as F
from math import gcd


def partitions(total, least=1):
    """All nondecreasing positive partitions, including () for total 0."""
    if total == 0:
        yield ()
    for a in range(least, total + 1):
        for tail in partitions(total - a, a):
            yield (a,) + tail


def orbits(r, ell):
    """Pairs (relative orbit length, size / m) of preterminal children."""
    for fixed in range(0, r if ell > 1 else 1):
        if (r - fixed) % ell:
            continue
        for moving in partitions((r - fixed) // ell):
            yield ((1, fixed),) * bool(fixed) + tuple((ell, a) for a in moving)


def transitions(r, H):
    """Necessary conditions only, relaxing labels and angular equation."""
    for p in range(2, r * H + 2):
        x = F(p * H, r * (p - 1))  # q(1 + lambda)
        ell = x.denominator
        if ell > r or (p-1)%ell:
            continue
        for parts in orbits(r, ell):
            if not 2 <= sum(d for d, a in parts) <= p:
                continue
            if all((p * a) % r == 0 for d, a in parts):
                continue
            values = [d * (a * x - F(H, p - 1)) for d, a in parts]
            if any(not h or h.denominator != 1 for h in values):
                continue
            positive = [(a, int(h)) for (_, a), h in zip(parts, values) if h > 0]
            assert 1 <= sum(h for a, h in positive) < H
            yield p, parts, positive


def check_preterminal(limit):
    # m,n >= 2. H>r treated as automatically feasible (overestimate).
    feasible = set()
    count = 0
    for r in range(1, limit + 1):
        for H in range(1, r + 1):
            for p, parts, positive in transitions(r, H):
                count += 1
                if all(h > a or (a, h) in feasible for a, h in positive):
                    feasible.add((r, H))
    assert all(H >= 8 and 2 * r - H >= 16 for r, H in feasible)
    print("preterminal r <=", limit, "transitions", count)
    print("relaxed survivors (r,H), H<r:", sorted(pair for pair in feasible if pair[1] < pair[0]))


def check_terminal(limit):
    count = kept = 0
    for m in range(2, limit + 1):
        for n in range(1, limit + 1):
            if gcd(m, n) != 1:
                continue
            for r in range(1, limit + 1):
                S = (m + n) * r - 1
                for H in range(1, limit + 1):
                    count += 1
                    ell = F((m + n) * H, S).denominator
                    assert ell == S // gcd(S, H)
                    assert (m * r % ell == 0 or n * r % ell == 0) == (
                        m * H % S == 0 or n * H % S == 0
                    )
                    if m * r % ell and n * r % ell:
                        continue
                    kept += 1
                    N = F(m * n * r * H, S)
                    assert N % (m * r) == 0 or N % (n * r) == 0
                    assert N <= F(m * n * H, m + n - 1)
                    assert n == 1 or H > r
    print("terminal tuples", count, "passing divisibility", kept)


def check_examples(limit):
    # f=(z+y^k)^b+y, g=z+y^k, J=-1. Only the leading weights are tested.
    for b in range(2, limit + 1):
        for k in range(2, limit + 1):
            q, s = k, b
            lam = F(b + 1, b * k) - 1
            T = b * (F(k - 1, k) + lam)
            D = 1 + lam - T
            assert T == F(1, k) and D == F(1, b * k)
            assert q * (s * (1 + lam) - T) == b and q * s * D == 1
    print("automorphism weight checks", (limit - 1) ** 2)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check_preterminal(22)
    check_terminal(18)
    check_examples(24)
