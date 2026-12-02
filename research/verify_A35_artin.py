"""Check the word identities used in the A=3/5 Artin obstruction."""
import sys
from hashlib import sha256
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(root))
from finite_35_quotients.verify_s6 import inverse, relator, signed_relations

source = root / "finite_a35/exact-3_5.json"
assert sha256(source.read_bytes()).hexdigest() == "8b753a448f45f52e4b93a7c663076ed58dcfbde06cc4e469502398d335341258"
relations, _ = signed_relations(source, 9)

def alternating(x, y, k):
    left = (x + y) * (k // 2) + (x if k % 2 else ())
    right = (y + x) * (k // 2) + (y if k % 2 else ())
    return relator(inverse(left) + right)

for i, j, length in [(2,5,2), (2,4,3), (1,4,2), (1,5,3), (2,6,2)]:
    assert alternating((i,), (j,), length) in relations
assert alternating((5,), (-4,2,4), 5) in relations
assert alternating((-4,3,4), (2,), 2) in relations

def after_identification(word):
    return tuple((1 if k > 0 else -1) *
                 (1 if abs(k) in (1,2,4,5) else abs(k)) for k in word)

for index, other, exponent in [(13,6,-1),(8,3,1)]:
    word = after_identification(relations[index-1])
    assert set(map(abs, word)) == {1, other}
    assert word.count(other) - word.count(-other) == exponent
    assert word.count(1) - word.count(-1) == -exponent
print("Verified Artin relations, commuting pairs, and both final exponent equations.")
