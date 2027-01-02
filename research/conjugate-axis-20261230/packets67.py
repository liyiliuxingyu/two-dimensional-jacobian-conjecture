"""Order identities only. No assertion of realizability for these integers."""
from math import gcd
from collections import Counter


def test(bound=35):
    counts = Counter()
    for s in range(2, bound+1):
        for m in range(1, s+1):
            for j in range(1, s//m+1):
                g = s-j*m
                for ell in range(1, bound+1):
                    D, rem = divmod(s*(ell+1)+(s+1)*m, ell)
                    if rem:
                        continue
                    r = ell*j
                    excess = r*D-s*(r+s+1)-s
                    assert excess == s*(j-1)-(s+1)*g
                    if excess < 0:
                        continue
                    counts['root-data'] += 1
                    assert gcd(ell, m+1) == gcd(ell, s+1) == 1
                    if j <= 2:
                        assert not g
                    if j > 1:
                        assert g <= j-2
                        if excess < m*(j-1):
                            continue
                    counts['after-spacing'] += 1
                    d, rem = divmod(m+ell+1, ell)
                    if not rem and D <= (s+1)*d-2:
                        assert ell == 1 and d == m+2 and D == (s+1)*d-2
                        counts['single-pole-equality'] += 1
                    v, u = divmod(m, ell)
                    if ell == 1 or not v or u >= ell-1:
                        continue
                    k = ell-1-u
                    dc, rem = divmod(s*(ell-1)-(s+1)*u, ell)
                    assert not rem
                    if dc < 0:
                        continue
                    assert dc < s and (s+1)*k == ell*(dc+1)-1
                    assert gcd(ell, k) == 1 and D+dc == (s+1)*(v+2)-2
                    assert m+ell+1+k == ell*(v+2)
                    counts['two-root-data'] += 1
    return dict(sorted(counts.items()))


if __name__ == "__main__":
    print("2<=s<=35, 1<=ell<=35, 1<=m<=s, 1<=J<=s/m")
    print(test())
