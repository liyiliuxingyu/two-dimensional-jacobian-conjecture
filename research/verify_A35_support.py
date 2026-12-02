"""Enumerate up to simultaneous relabeling of the sheets not used so far."""
import argparse
import hashlib
import itertools
import sys
from functools import lru_cache
from pathlib import Path

def search(kind, limit, words):
    s = sum(kind)
    identity = bytes(range(limit))
    padding = bytes(range(limit, 256))
    order = (2, 4, 5, 1, 6, 3)
    checks = [[w for w in words if max(order.index(abs(i)) for i in w) == j]
              for j in range(6)]
    tables = {}
    counts = [0] * 6

    @lru_cache(None)
    def candidates(old):
        found = set()
        for new in range(min(limit-old, s)+1):
            # Permutations of all unused letters fix the existing tuple. Relabel
            # new letters consecutively, in order of their first occurrence
            # in a chosen cycle listing of the candidate permutation.
            for slots in itertools.combinations(range(s), new):
                for used in itertools.permutations(range(old), s-new):
                    it = iter(used)
                    letters = [old+slots.index(i) if i in slots else next(it) for i in range(s)]
                    p = bytearray(identity)
                    offset = 0
                    for length in kind:
                        cyc = letters[offset:offset+length]
                        for a,b in zip(cyc,cyc[1:]+cyc[:1]):
                            p[a] = b
                        offset += length
                    found.add((bytes(p),old+new))
        result = []
        for p, used in sorted(found):
            inv = bytearray(identity)
            for i, k in enumerate(p):
                inv[k] = i
            result.append((p + padding, bytes(inv) + padding, used))
        return result

    @lru_cache(maxsize=32)
    def commuting(old, q):
        return [row for row in candidates(old)
                if q[:limit].translate(row[0]) == row[0][:limit].translate(q)]

    def visit(j, old):
        # x5 commutes with x2, x1 with x4, x6 with x2. Each such
        # relation is checked again by the full relator test below.
        partner = {2: 2, 3: 4, 4: 2}.get(j)
        rows = commuting(old, tables[partner]) if partner else candidates(old)
        for p, inv, used in rows:
            if j == 1 and p == tables[2]:
                continue  # x2=x4 forces a cyclic image by the Artin obstruction
            g = order[j]
            tables[g], tables[-g] = p, inv
            for w in checks[j]:
                prod = identity
                for i in w:
                    prod = prod.translate(tables[i])
                if prod != identity:
                    break
            else:
                counts[j] += 1
                if j < 5:
                    visit(j+1,used)
                else:
                    print("witness", [list(tables[k][:limit]) for k in range(1,7)],flush=True)

    visit(0,0)
    return counts

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root",type=Path)
    ap.add_argument("types",nargs="+",help="cycle lengths separated by commas")
    ap.add_argument("--limit",type=int,help="degree cap; default covers every degree")
    args = ap.parse_args()
    sys.path.insert(0,str(args.root.resolve()))
    from finite_35_quotients.verify_s6 import signed_relations
    path = args.root / "finite_a35/exact-3_5.json"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == "8b753a448f45f52e4b93a7c663076ed58dcfbde06cc4e469502398d335341258"
    words,_ = signed_relations(path,9)
    from finite_35_quotients.verify_s6 import inverse, relator
    def alternating(x, y, k):
        left = (x+y)*(k//2) + (x if k%2 else ())
        right = (y+x)*(k//2) + (y if k%2 else ())
        return relator(inverse(left)+right)
    u = (-4,2,4)
    v = (-5,)+u+(5,)
    pairs = [((2,),(4,),3), ((2,),(5,),2), ((5,),u,5),
             ((1,),(4,),2), ((1,),(5,),3), ((1,),v,2)]
    assert all(alternating(x,y,k) in words for x,y,k in pairs)
    for item in args.types:
        kind = tuple(map(int,item.split(",")))
        assert all(k>=2 for k in kind)
        # Six conjugate generators move at most 6s letters altogether.
        limit = args.limit or 6*sum(kind)
        assert sum(kind)<=limit<=255
        print(kind,limit,search(kind,limit,words),flush=True)
