"""Normalized by the common b. Checks necessary local tests only."""
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd

def tables():
    for e in range(2, 16):
        for n in range(1, e):
            if gcd(e, n) != 1:
                continue
            for a in range(2, 10):
                for u in range(1, a+1):
                    if n*u >= e:
                        break
                    D = a // gcd(a, e-n*u)
                    for s in range(1, 4):
                        for f in range(1, 7):
                            if (1+f*s) % (n*D):
                                continue
                            M = e*((1+f*s)//n)
                            for z in range(D, 17, D):
                                if gcd(n*z, f) != 1:
                                    continue
                                W = e*z
                                for hh in combinations_with_replacement(range(5), s):
                                    m = [u+a*h for h in hh]
                                    m.insert(0, M-f*sum(m))
                                    if m[0] < u or (m[0]-u) % a:
                                        continue
                                    L = [n*z*x-W for x in m]
                                    assert L[0] % f == 0
                                    L[0] //= f
                                    if not all(L):
                                        continue
                                    assert sum(L) == 0
                                    assert all(x % a == 0 for x in L)
                                    r = z//D
                                    d = a//D
                                    w = (e-n*u)//d
                                    assert gcd(D,w) == 1
                                    for i, (x,y) in enumerate(zip(m,L)):
                                        assert y % (a*r) == 0
                                        assert (f if i == 0 else 1)*y == a*r*(n*D*((x-u)//a)-w)
                                        assert (n*x > e) == (y > 0)
                                        # Boundary and return on each full circle, projected mod a.
                                        for label in range(abs(y)):
                                            assert ((label+x)%abs(y))%a == (label+u)%a
                                            assert ((label+1)%abs(y))%a == (label+1)%a
                                        assert abs(y)//gcd(abs(y),e-n*x) == z
                                    assert s*z//gcd(s*z,1-n*(M//e)) == z
                                    assert s*z % D == 0 and M//e % D == 0
                                    P = sum(x for x in L if x > 0)
                                    G = gcd(*L)
                                    assert 0 < P < s*W
                                    assert min(x for x,y in zip(m,L) if y>0) >= a+max(
                                        x for x,y in zip(m,L) if y<0)
                                    yield (e,n,a,u,s,f,z,tuple(m),tuple(L),G,P)

counts = Counter()
examples = {}
for row in tables():
    e,n,a,u,s,f,z,m,L,G,P = row
    D = a//gcd(a,e-n*u)
    r = z//D
    counts["balanced"] += 1
    if any(y<0 and x % abs(y)==0 for x,y in zip(m,L)):
        continue
    counts["no ordinary negative"] += 1
    if P//G < s:
        continue
    assert P//a >= s*(G//a) >= s*r
    counts["sphere"] += 1
    kind = "equal" if P//a == s*r else "strict"
    if kind == "equal":
        assert G == a*r
    counts[kind] += 1
    if D > 1 and s*z >= 2*D and s >= 2:
        examples.setdefault(kind, row)
print("ranges: 2<=e<=15, 1<=n<e, 2<=a<=9, 1<=u<=a,")
print("1<=s<=3, 1<=f<=6, 1<=z<=16, 0<=h_i<=4 for i>0")
print(sorted(counts.items()))
print("order: e,n,a,u,s,f,z,m/b,J/b,G/b,P*/b")
for kind, row in sorted(examples.items()):
    print(kind, row)
assert len(examples) == 2
terminal = 0
for p in range(3, 18):
    for q in range(2,p):
        if gcd(p,q)>1:
            continue
        for g in range(1, p+1):
            if p%g and q%g:
                continue
            for m in range(1,81):
                for t in range(1,10):
                    J, rest = divmod(((p+q)*m-1)*t,g)
                    if rest or gcd(g,(p+q)*t)>1:
                        continue
                    assert J > m and m%J == m
                    terminal += 1
print("terminal rows, p<=17, m<=80, L_t<=9:",terminal)
