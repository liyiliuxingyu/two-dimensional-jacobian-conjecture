"""Second implementation via reduced widths, with no G432(d) pruning."""
from fractions import Fraction as Fr
from functools import cache
from math import gcd
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def partitions(total, ceiling):
    if total == 0:
        return ((),)
    return tuple((v,)+t for v in range(min(total, ceiling), 0, -1)
                 for t in partitions(total-v, v))


def evaluator(p, q):
    S = p+q

    @cache
    def solve(m, J, limit):
        result = set()
        for s in range(1, p+1):
            if q % s and p % s:
                continue
            x, rem = divmod(J*s, S*m-1)
            if rem == 0 and gcd(s, S*x) == 1 and Fr(S*x, s) < limit:
                result.add((0, 0, p*q*m*x//s))
        for _, w, triples in possible(m, J):
            if w < limit:
                result.update(triples)
        return result

    @cache
    def possible(m, J):
        answer = []
        for f in range(1, m+1):
            # ell >= 2 gives m*j <= 2*f*J.
            for j in range(f*J//m+1, 2*f*J//m+1):
                if gcd(f, j) != 1:
                    continue
                W = m*j-f*J
                if j >= S*W or j % W == 0:
                    continue
                ell, rem = divmod(m*j, W)
                if rem or (ell-1) % f:
                    continue
                cap = (ell-1)//f
                triples = set()
                for total in range(1, m//f+1):
                    z = m-total*f
                    if f == 1 and z == 0:
                        continue
                    for parts in partitions(total, total):
                        if len(parts) > cap:
                            continue
                        if all(a*j % W == 0 for a in (z,)+parts):
                            continue
                        I = [(z*j-W)//f] + [a*j-W for a in parts]
                        I += [-W]*(cap-len(parts))
                        if 0 in I or sum(map(abs, I)) < 2*cap*gcd(*I):
                            continue
                        choices = []
                        for h, a, mult in zip(I, (z,)+parts, [1]+[f]*len(parts)):
                            if a == 0:
                                continue
                            if h < 0:
                                if h != -a:
                                    break
                                line = {(1, mult*a, 0)}
                            else:
                                line = {(t, mult*Z, D)
                                        for t, Z, D in solve(a, h, Fr(j*mult, f))}
                            if not line:
                                break
                            choices.append(line)
                        else:
                            for tup in product(*choices):
                                triples.add(tuple(map(sum, zip(*tup))))
                answer.append((ell, Fr(j, f), triples))
        return answer

    return possible, solve


if __name__ == "__main__":
    from cylinder23 import recursor
    for p, q in [(3, 2), (4, 3), (5, 2)]:
        split, subtree = recursor(p, q)
        possible, solve = evaluator(p, q)
        trials = hits = degree = 0
        for m in range(1, 13):
            for J in range(1, 37):
                table = {ell: rows for ell, w, rows in possible(m, J)}
                whole = solve(m, J, Fr((p+q+1)*J+2))
                assert whole == subtree(m, J, 0, 1)
                for ell in range(2, (p+q)*m):
                    a = split(m, J, ell)
                    assert a == table.get(ell, set()), (p, q, m, J, ell)
                    trials += 1
                    hits += bool(a)
                    degree += len(a)
        print("ratio", p, q, "states", 12*36, "splits", trials, "nonempty", hits,
              "triples", degree)
        assert hits > 0
    print("exact agreement over the listed ranges")
