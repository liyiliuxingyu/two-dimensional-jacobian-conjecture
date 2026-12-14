"""Cabled rotations on five sheets, from the integer rows in G64."""
from itertools import permutations
from math import gcd
from functools import cache
from contextlib import redirect_stdout
import io
from checkgeo7 import check_degrees

if not __debug__:
    raise RuntimeError("Enable assertions")

one = tuple(range(5))
group = list(permutations(one))


@cache
def mul(a, b):
    return tuple(a[i] for i in b)


@cache
def power(a, n):
    b = one
    for i in range(n % 60):
        b = mul(b, a)
    return b


@cache
def act(a, b):
    return mul(mul(a, b), power(a, -1))


def parity(a):
    return sum(i > j for k, i in enumerate(a) for j in a[k+1:]) % 2


def transitive(s):
    reach = {0}
    for _ in range(4):
        reach |= {a[i] for i in reach for a in s}
    return len(reach) == 5


@cache
def solve(tree, P, b):
    if mul(P, b) != mul(b, P):
        return set()
    if not tree:
        return {(P,)} if sum(i!=j for i,j in enumerate(P)) == 2 else set()
    (k,j,w), *rest = tree
    assert gcd(k,j)==1
    child_b = mul(power(b,k),power(P,-j))
    factors = [mul(power(b,-i),power(P,i*j//k)) for i in range(k)]
    out = set()
    for D in group:
        if parity(D)!=w%2 or act(child_b,D)!=D:
            continue
        c = [None]*k
        for i,t in enumerate(factors):
            c[i*j%k] = t
        r = one
        for t in c:
            r = mul(r, act(t,D))
        if r!=P:
            continue
        for block in solve(tuple(rest), D, child_b):
            out.add(tuple(act(t,a) for t in c for a in block))
    return out


def decode(row):
    E, n, m, middle, d, u, h, b, delta = row
    a, old, w = 0, 0, n
    tree = []
    ps = []
    for e,r in ((gcd(n,m),m),) + middle + ((1,u),):
        assert a%w==0
        p = r-a//w
        assert gcd(w,p)==e
        if tree and p>=old:
            print("invalid order", row, old,p)
            return None,None
        tree.append((w//e,(p-old)//e,e))
        ps.append(p)
        a += (w-e)*p
        old,w = p,e
    assert 1-n-old==h and a==2*delta+n-1
    return tuple(tree), ps


if __name__=="__main__":
    with redirect_stdout(io.StringIO()):
        rows = check_degrees()
    count = skipped = kept = 0
    for row in rows:
        tree,ps = decode(row)
        if tree is None:
            skipped += 1
            continue
        solutions = [x for P in group if parity(P)==0 for x in solve(tree,P,one)]
        good = [x for x in solutions if transitive(x)]
        count += 1
        kept += bool(good)
        print(row[:3],ps,tree, len(solutions),len(good),flush=True)
    assert (count, skipped, kept) == (15, 3, 5)
