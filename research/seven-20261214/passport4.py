"""A15--A17. Exact existence test under the proposed local realization theorem.
Print one witness. A successful test is not an example of a Keller map.
"""
from fractions import Fraction as Q
from functools import cache
from math import gcd
from pathlib import Path
from typing import NamedTuple
import sys

if not __debug__:
    raise RuntimeError("Assertions required")


class Node(NamedTuple):
    size: int
    label: int
    order: Q
    period: int
    children: tuple  # (orbit length, representative) pairs


def solve(r, chars, m, e, ell=1, h=0, full_depth=False):
    """Return a witness, or None. For ell > 1 prescribe (xi*z, xi**h*y)."""
    if not (r >= 2 and m >= 1 and e >= 2 and ell >= 1 and gcd(h, ell) == 1):
        raise ValueError("Bad local data")
    if m % ell or (h+e) % ell:
        return None
    prev, g, data = r, r, []
    for c in chars:
        g1 = gcd(g, c)
        if c <= prev or g1 == g:
            raise ValueError("Not an increasing characteristic sequence")
        data.append((c, Q(r+c, r), r//g))
        prev, g = c, g1
    if g != 1:
        raise ValueError("Incomplete characteristic sequence")

    def passport(parts, fixed, k, p, q, n):
        # parts lists one size per moving orbit (all children for k=1).
        l = k*len(parts) + int(bool(fixed))
        if l < 2 or (n-1) % k:
            return False
        poles = [p*t-q for t in parts]
        if fixed:
            if (p*fixed-q) % k or (n-l) % k:
                return False
            poles.append((p*fixed-q)//k)
            zeros = [q]*((n-l)//k)
        elif k == 1:
            zeros = [q]*(n-l)
        else:
            if q % k or (n-l-1) % k:
                return False
            zeros = [q]*((n-l-1)//k)+[q//k]
        assert sum(poles) == sum(zeros)
        assert len(poles)+len(zeros) == (n-1)//k+1
        good = sum(poles) >= gcd(*poles, *zeros)*((n-1)//k)
        assert good == any(t % q for t in (*parts, fixed))
        return good

    @cache
    def build(s, limit, earlier, outside, a):
        if s == 1:
            return 1
        for j in range(limit):
            if full_depth and j != limit-1:
                continue
            c, beta, unit = data[j]
            p, q = beta.numerator, beta.denominator
            if s % q or s % unit or s < 2*unit:
                continue
            n = s*p//q
            lam = (e-beta*outside)/(n-1)
            if lam <= earlier:
                continue
            k = (a*(lam-h)/ell).denominator
            if (n-1) % k or k*unit > s:
                continue

            def child(t, mult):
                if (j == 0) != (t == 1):
                    return None
                return build(t, j, lam, outside+(s-t)*lam, a*mult)

            # A last split can have only singletons, avoiding deep recursion.
            if j == 0:
                fixed = 0 if k == 1 else s % k
                if fixed <= 1 and passport([1]*(s//k), fixed, k, p, q, n):
                    return Node(s, c, lam, a, ((1, 1),)*fixed+((k, 1),)*(s//k))
                continue

            # A17: only total size and the flag q does not divide some size
            # matter. A backpointer stores a decomposition, not all partitions.
            budget = s//k
            back = {(0, False): None}
            for t in range(unit, min(s-1, budget)+1, unit):
                tnode = child(t, k)
                if tnode is None:
                    continue
                for rem in range(t, budget+1, unit):
                    for flag in (False, True):
                        before = (rem-t, flag)
                        if before in back:
                            after = (rem, flag or bool(t % q))
                            back.setdefault(after, (before, t, tnode))
            for fixed in (range(0, s, unit) if k > 1 else [0]):
                if (s-fixed) % (unit*k):
                    continue
                extra = ()
                if fixed:
                    znode = child(fixed, 1)
                    if znode is None:
                        continue
                    extra = ((1, znode),)
                for flag in (True, False):
                    key = ((s-fixed)//k, flag)
                    if key not in back or not (flag or fixed % q):
                        continue
                    parts, nodes = [], []
                    while back[key] is not None:
                        key, t, tnode = back[key]
                        parts.append(t)
                        nodes.append((k, tnode))
                    assert passport(parts, fixed, k, p, q, n)
                    return Node(s, c, lam, a, extra+tuple(nodes))
        return None

    return build(r*m, len(data), Q(0), Q(0), 1)


def degree(tree, r, b, e):
    def leaf_sum(t):
        return sum(mult*(leaf_sum(ch) if ch != 1 else t.order)
                   for mult, ch in t.children)
    ans = Q(b, r+b)*(tree.size*e+leaf_sum(tree))
    assert ans.denominator == 1
    return int(ans)


def grid():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"slices-20261214"))
    from crosscheck import classified
    for emin, emax, rmax, mmax in [(2, 6, 12, 6), (7, 7, 16, 8)]:
        count = hits = 0
        for e in range(emin, emax+1):
            for r in range(2, rmax+1):
                upper = r*(e-1)+1
                for b in range(r+1, upper+1):
                    g = gcd(r, b)
                    if g == r:
                        continue
                    seqs = [(b,)] if g == 1 else [
                        (b, c) for c in range(b+1, upper+2*g+1) if gcd(g, c) == 1]
                    for seq in seqs:
                        for m in range(1, mmax+1):
                            count += 1
                            M, B = r*m, b*m
                            S, t = M+B-1, M//2
                            target = classified(r,m,e,seq) if e < 7 else (
                                (7*M) % S == 0 or (7*B) % S == 0 or
                                (M == 2*t and B == 3*t and t >= 4 and t != 6
                                 and len(seq)>1 and m*seq[1] == 5*t-6))
                            tree = solve(r, seq, m, e)
                            assert bool(tree) == target, (r,seq,m,e,target,tree)
                            hits += int(target)
                            if tree:
                                degree(tree, r, b, e)
        print("A16 vs closed formulas e =", emin, "to", emax, count, "inputs,", hits, "pass")


if __name__ == "__main__":
    grid()
    for r, seq, e, expected in [
            (8,(20,38,49),28,175), (8,(36,38,49),28,189),
            (16,(40,60,69),21,255), (36,(54,63,73),12,270),
            (1224,(1836,2142,2295,2449),24,18144)]:
        t = solve(r, seq, 1, e, full_depth=True)
        assert t and degree(t,r,seq[0],e) == expected
        print("A16:",r,seq,e,"first order",t.order,"degree",expected)
    first = solve(1224, (1836,2142,2295,2449), 1, 24)
    assert degree(first,1224,1836,24) == 17920
    print("Alternative tree skips 2142: degree 17920, not 18144.")
    # For single characteristic pairs compare against C18 with prescribed action.
    tests = passed = 0
    for r in range(2,8):
        for b in range(r+1,2*r+3):
            if gcd(r,b)>1:
                continue
            for m in range(2,9):
                for ell in range(2,m+1):
                    if m % ell:
                        continue
                    for e in range(2,30):
                        if gcd(e,ell)>1:
                            continue
                        S = m*(r+b)-1
                        expected = e*r % S == 0 or e*b % S == 0
                        assert bool(solve(r,(b,),m,e,ell,-e)) == expected
                        tests += 1
                        passed += expected
    print("A17 cyclic vs C18:", tests, "inputs,", passed, "pass")
