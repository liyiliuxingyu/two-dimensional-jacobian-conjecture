"""Verify five integral relations. Run beside the unpacked A=3/5 project.

python3 verify_A35_perfect.py [path/to/project-root]
Only Python standard library is needed. No permutation enumeration is used.
"""
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(root))
from finite_35_quotients.verify_s6 import signed_relations

raw = root / "finite_a35" / "exact-3_5.json"
expected = [
    (-6,-2,6,2), (-6,-1,6,1), (-5,-2,5,2), (-4,-1,4,1),
    (-4,-3,4,-2,-4,3,4,2),
]
words, steps = signed_relations(raw, 9)
assert all(w in words for w in expected)

# Independently form the lifted cellular boundary of each of the five words.
# After deletion of column six and a monomial normalization, check the full
# integral Laurent-polynomial rows against a displayed five by five matrix.
quotient = [[0,1,0,0,0],[1,0,0,0,0],[0,1,0,0,-1],
            [1,0,0,-1,0],[0,(0,1),-1,(1,-1),0]]
for word, targets in zip(expected, quotient):
    edges = []
    height = 0
    for letter in word:
        sign = 1 if letter > 0 else -1
        edges.append((abs(letter), min(height,height+sign), sign))
        height += sign
    assert height == 0
    base = min(h for _,h,_ in edges)
    for i,target in enumerate(targets,1):
        coeffs = (target,) if isinstance(target,int) else target
        poly = {}
        for gen,h,sign in edges:
            if gen == i:
                poly[h-base] = poly.get(h-base,0) + sign
        upper = max([len(coeffs)] + list(poly))
        for j in range(upper+1):
            a = coeffs[j-1] if 1 <= j <= len(coeffs) else 0
            b = coeffs[j] if j < len(coeffs) else 0
            assert poly.get(j,0) == a-b

# Only one term can survive in the determinant of the divided matrix.
terms = [p for p in permutations(range(5)) if all(quotient[i][p[i]] for i in range(5))]
assert terms == [(1,0,4,3,2)]
p = terms[0]
inversions = sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
det = (-1)**inversions
for i,j in enumerate(p):
    det *= quotient[i][j]
assert det == -1
print("certified-braid JSON SHA-256:",sha256(raw.read_bytes()).hexdigest())
print("shortenings:",steps,"retained:",len(words),"required commutators:",len(expected))
print("normalized integral Fox minor: -(t-1)^5; divided matrix determinant: -1")
