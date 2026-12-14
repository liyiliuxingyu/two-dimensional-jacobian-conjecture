"""Compare C12/C13 necessary conditions with C14--C16 for a finite grid."""
from math import gcd
from sieve import invariant_paths

if not __debug__:
    raise RuntimeError("Assertions are required")


def classified(r, m, e, chars):
    M, B = r*m, chars[0]*m
    if B in ((e-1)*M+1, (e-1)*(M-1)):
        return True
    if e <= 3:
        return False
    if e == 4:
        return B == M+1
    if e == 5:
        return 2*B in (3*M+2, 3*M-3)
    assert e == 6
    if B in (M+1, 2*M-2, 2*M+1):
        return True
    p = M//2
    return (M == 2*p and m == 1 and p >= 3 and p % 2 == 1 and
            chars == (3*p, 4*p+1))


def run():
    yes = total = 0
    for r in range(2, 13):
        for e in range(2, 7):
            for b in range(r+1, r*(e-1)+2):
                g = gcd(r, b)
                if g == r:
                    continue
                sequences = [(b,)] if g == 1 else [
                    (b, c) for c in range(b+1, r*(e-1)+2*g+2) if gcd(g, c) == 1]
                for chars in sequences:
                    candidates = {m for m, _ in invariant_paths(r, e, chars)}
                    for m in range(1, 7):
                        total += 1
                        if classified(r, m, e, chars):
                            yes += 1
                            assert m in candidates, (r, m, e, chars)
    print("C14-C16 grid:", total, "inputs;", yes, "positive cases passed C13.")
    for c in (11, 13):
        print("r=6 m=1 e=6 chars=(9,%d) classified:" % c,
              classified(6, 1, 6, (9, c)),
              "passes necessary sieve:", any(m == 1 for m, _ in invariant_paths(6, 6, (9, c))))
    print("This test does not assert sufficiency of the sieve.")


if __name__ == "__main__":
    run()
