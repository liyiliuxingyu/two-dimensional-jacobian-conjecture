"""Finite tests for G6355--6361, with no geometric existence assumption."""
from math import gcd

def zero_cases():
    rows = []
    for n, bar in [(1, 2), (2, 1)]:
        for q in range(1, 4):
            for d in [1, 3]:
                for u in range(3):
                    if q*d != 3-n*u:
                        continue
                    if not u or q*bar == 1:
                        mode = "filled" if not u else "one"
                    elif q*bar == 2:
                        assert u == 2
                        mode = "two-marks"
                    else:
                        assert (q, d, n, bar, u) == (2, 1, 1, 2, 1)
                        mode = "four-cycle"
                    rows.append((n, q, d, u, mode))
    return rows

def endpoints(cap):
    rows = []
    for p in range(3, cap+1):
        for q in range(2, p):
            if gcd(p, q) != 1:
                continue
            for n in [1, 2]:
                expected = []
                if (6*p//n-1) % (p-q) == 0:
                    M = (6*p//n-1)//(p-q)
                    expected = [(1, p, M, n*M-3)]
                got = []
                for h in range(1, p+1):
                    if p % h and q % h:
                        continue
                    for r in range(1, 2*h+1):
                        # Solve the first two equations for M, not for the pole.
                        den = 2*h-r*(p+q)
                        if den <= 0 or (6*h//n-r) % den:
                            continue
                        M = (6*h//n-r)//den
                        ell = n*M-3
                        if ell <= 0:
                            continue
                        assert (2//n)*ell*h == r*((p+q)*M-1)
                        assert (q*M-1) % p == 0 and gcd(M,h) == 1
                        assert (p-q)*ell % 3 and (n==2 or M%2==1)
                        got.append((r, h, M, ell))
                assert got == expected
                rows += [(p, q, n, *x) for x in got]
    return rows

def marked():
    count = 0
    for b in range(1, 10):
        for z in range(2, 60):
            length = 2*z
            for j in range(1, z):
                L = b*length
                e = (L-2*b*j+b*j)//b
                assert j < e < length
                count += 1
    return count

if __name__ == "__main__":
    print("zero cases (n,q,d,u,mode)", zero_cases())
    print("two distinct marks, positive contact", marked())
    ans = endpoints(80)
    assert ans[:2] == [(3, 2, 1, 1, 3, 17, 14), (3, 2, 2, 1, 3, 8, 13)]
    print("1<q<p<=80, endpoint rows", len(ans))
    print("first two (p,q,n,r,h,M,ell)", ans[:2])
    print("These integer rows do not construct any covering.")
