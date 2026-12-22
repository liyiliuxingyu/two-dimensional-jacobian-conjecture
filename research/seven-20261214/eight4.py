"""A18 and A19: compare closed conditions with the finite tree search."""
from math import gcd
from passport4 import solve

if not __debug__:
    raise RuntimeError("Assertions required")


def classify(r, b, c, m, e, ell):
    """Two or more characteristic exponents. Assume ell | m, h = -e."""
    M, B, C = r*m, b*m, c*m
    S = M+B-1
    if e*M % S == 0 or e*B % S == 0:
        return True
    if e == 7:
        p = M//2
        return (M == 2*p and B == 3*p and C == 5*p-6 and
                p >= 4 and p != 6 and 3 % ell == 0)
    assert e == 8
    p = M//3
    if (M == 3*p and p >= 2 and B == 4*p and C == 5*p+1
            and gcd(p+1, 6) > 1):
        return ell == 1
    p = M//2
    if M != 2*p:
        return False
    if B == 5*p and C == 6*p+1 and p % 3 == 2:
        return ell == 1
    if B == 3*p and C == 6*p+1 and p >= 3 and p % 2 == 1:
        return ell == 1
    return (B == 3*p and C == 6*p-15 and p >= 7 and p != 15
            and p % 2 == 1 and 5 % ell == 0)


def grid(e):
    count = accepted = 0
    for r in range(2, 24):
        for b in range(r+1, 3*r+2):
            g = gcd(r, b)
            if g in (1, r):
                continue
            for c in range(b+1, 4*r+2):
                g2 = gcd(g, c)
                if g2 == g:
                    continue
                chars = (b, c) if g2 == 1 else (b, c, c+1)
                for m in range(1, 10):
                    for ell in range(1, m+1):
                        if m % ell or gcd(ell, e) > 1:
                            continue
                        result = bool(solve(r, chars, m, e, ell, -e))
                        expected = classify(r, b, c, m, e, ell)
                        assert result == expected, (r, chars, m, e, ell)
                        count += 1
                        accepted += result
    print("A18/A19, e =", e, "tested", count, "accepted", accepted)


if __name__ == "__main__":
    for e in (7, 8):
        grid(e)
    for r, chars, m, e, ell, expected in [
        (4, (6, 7), 2, 7, 2, False),
        (6, (9, 13), 3, 7, 3, True),
        (10, (15, 27), 5, 8, 5, True),
        (6, (9, 17), 15, 8, 3, False),
        (6, (9, 17), 15, 8, 5, True),
        (6, (9, 17), 15, 8, 15, False),
    ]:
        assert solve(r, chars, m, e)
        assert bool(solve(r, chars, m, e, ell, -e)) == expected
        assert classify(r, *chars[:2], m, e, ell) == expected
    print("Six prescribed-action comparisons passed.")
