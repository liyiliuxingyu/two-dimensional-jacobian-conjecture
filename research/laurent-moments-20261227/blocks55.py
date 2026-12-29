"""Exact checks for G2821-G2830. No point sampling or floating point."""
from collections import Counter
from functools import cache
from math import gcd, isqrt


@cache
def sizes(D):
    return sorted({j for d in range(2, isqrt(D)+1) if D % d == 0
                   for j in (d, D//d)})


def paired(q, h, m, p, D, t):
    # Count every intersection once, first with the single block b=D.
    assert h*t + h*(q-1)*m + h*(q*h-1) + h*(h-1) + h*(p-1) == 2*h*(D-1)
    if h == 1:
        return
    assert t >= h-1 >= 1
    assert D-(q-1)*(m+1) == q*(h-1)
    for b in sizes(D):
        n = D//b
        # Clear n in all lower bounds. Z_1 can be omitted throughout.
        pole = h * max(0, q*h-n)
        inf = h * max(0, h-n)
        target = 2*n*h*(b-1)
        if b >= h+1:
            if n == 2:
                assert D-(q-1)*(m+1) > 0
                counts["Two blocks"] += 1
            else:
                assert n*t*h + pole + inf > target
                counts["Boundary at 0 and infinity"] += 1
        elif (h+1) % b:
            counts["Length divisibility"] += 1
        else:
            assert h >= 2*b-1
            if q >= 3:
                assert n*t*(b-1) + pole > target
                counts["Higher q"] += 1
            else:
                assert n*(t*(b-1)+h*min(m,b-1)) + pole > target
                counts["Quadratic short" if m < b else "Quadratic long"] += 1


@cache
def shifts(a, v1, s1, v2, s2, v3):
    todo = [(0, 0)]
    seen = set(todo)
    for x, i in todo:
        for y, j in ((v1, s1), (v2, s2), (v3, 0)):
            e = ((x+y) % a, i ^ j)
            if e not in seen:
                todo.append(e)
                seen.add(e)
    return frozenset(seen)


def group(q, p, l, k, a):
    u = (q-1)*l
    C = ((q-1)*p*l-1)*(q*l-1)
    sym = (p*k % 2 or p*u % 2)
    L = shifts(a, k % a, p*k % 2, u % a, p*u % 2, C % a)
    w = gcd(a, k, q-1, l-1)
    correlated = sym and a % 2 == 0 and l % 2
    pred = {(x, z) for x in range(0, a, w) for z in range(sym+1)
            if not correlated or z == x % 2}
    assert L == pred
    assert len(L)*w*(1+int(correlated)) == a*(1+sym)


counts = Counter()
tested = lifted = 0
for q in range(2, 17):
    for p in range(1, 17):
        if gcd(p, q) != 1:
            continue
        for l in range(1, 25):
            for k in range(1, 25):
                m, h = p*l, p*k
                D = q*(h+m)-m-1
                t = (q-1)*(h+m)-p-1
                paired(q, h, m, p, D, t)
                tested += 1
                if D > 2 and max(p, q, l, k) <= 9:
                    for a in range(1, 37):
                        group(q, p, l, k, a)
                        lifted += 1
print("All-sheet contact identities", tested)
print("Nontrivial block-size tests", sum(counts.values()))
for key, value in sorted(counts.items()):
    print(key, value)
print("Shift and sign subgroups from actual generator pairs", lifted)
