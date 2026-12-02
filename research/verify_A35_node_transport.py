"""Check the A=3/5 node marking and its transport. Python 3 and SymPy.
With an argument, check the three rows of the published exact braid JSON as well.
Argument may be its file path or the root containing finite_a35/exact-3_5.json.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys

import sympy as sp


ROWS = {
    "2": ([3, 2, 4, 3, 1, 5, -2, -4], [-3, 2, 4, 2, 4, 3]),
    "3": ([3, 2, 4, -1, -5, -2, -4, -3, -2, -4, -1, -5, -3, -2, -4],
          [2, 4, 2, 4]),
    "4": ([3, 2, 4], [1, 5, 1, 5]),
}
SOURCE_HASH = "8b753a448f45f52e4b93a7c663076ed58dcfbde06cc4e469502398d335341258"


def inverse(word):
    return tuple(-s for s in reversed(word))


def free(*words):
    stack = []
    for word in words:
        for s in word:
            if stack and stack[-1] == -s:
                stack.pop()
            else:
                stack.append(s)
    return tuple(stack)


def conjugate(word, by):
    return free(by, word, inverse(by))


def transport(braid):
    words = [(i,) for i in range(1,7)]
    for s in braid:
        i = abs(s)-1
        x,y = words[i:i+2]
        words[i:i+2] = (y, conjugate(x,inverse(y))) if s>0 else (conjugate(y,x), x)
    return words


def check_discriminants():
    t,L,H = sp.symbols('t L H')
    projection = t**6+t**2-L
    implicit = sp.resultant(projection, 5*t**9+3*t**5-5*H, t)
    assert sp.degree(implicit,H) == 6
    quartic = 3375*L**4+72*L**2-16
    assert sp.factor(sp.discriminant(projection,t)) == 64*L*(27*L**2+4)**2
    discriminant = sp.discriminant(implicit,H)
    expected = L**5*(27*L**2+4)**6*(125*L**2+12)**2*quartic**4
    assert sp.cancel(discriminant/expected) == 59604644775390625000000
    irreducible = sp.Poly(quartic,L)
    assert irreducible.is_irreducible
    field = sp.QQ.alg_field_from_poly(irreducible,'r')
    r = field.ext
    P = sp.Poly(implicit.subs(L,r),H,domain=field)
    g = P.gcd(P.diff())
    assert g == sp.Poly(H**2+8*r**3+16*r/25,H,domain=field)
    assert g.gcd(g.diff()).degree() == 0 and g.gcd(P.diff().diff()).degree() == 0

    # Each polynomial is evaluated along the specified real or imaginary axis.
    # Opposite signs in these disjoint intervals account for all roots by degree.
    real_q = lambda x: 3375*x**4+72*x**2-16
    imag_q = lambda x: 3375*x**4-72*x**2-16
    imag_tangent = lambda x: 4-27*x*x
    imag_node = lambda x: 12-125*x*x
    centers = [(F(0),F(0))]
    delta = F(1,1000)
    for c,poly,on_real in [(F(243,1000),real_q,True),(F(283,1000),imag_q,False),
                           (F(385,1000),imag_tangent,False),(F(310,1000),imag_node,False)]:
        for x in (c,-c):
            assert poly(x-delta)*poly(x+delta) < 0
            centers.append((x,0) if on_real else (0,x))
    for (x,y),(a,b) in combinations(centers,2):
        assert abs(x-a)+abs(y-b)>F(1,40)+delta
    # At each quartic root the six t values are distinct. The two double image
    # roots each contribute >=2 to the H-discriminant valuation. Their sum is
    # exactly 4, so the two contacts are both simple transverse nodes.
    print("quartic fibers: two double H values, two simple H values; both contacts transverse")


def check_markings(path=None):
    if path is not None:
        if path.is_dir():
            path = path / "finite_a35" / "exact-3_5.json"
        raw = path.read_bytes()
        assert sha256(raw).hexdigest() == SOURCE_HASH
        data = json.loads(raw)
        assert F(data["radius"]) == F(1,40)
        rows = {row["name"]:row for row in data["lassos"]}
        centers = {"2":(0,F(283,1000)), "3":(0,F(-283,1000)), "4":(F(243,1000),0)}
        for name,(stem,local) in ROWS.items():
            r = rows[name]
            assert tuple(map(F,r['center'])) == centers[name]
            assert (r["stem"],r["local"]) == (stem,local)
            # The full certified word can commute letters relative to stem * local * stem^-1.
            assert transport(r["word"]) == transport(stem + local + list(inverse(stem)))
    a,b,c,d = (1,), (2,), (4,), (5,)
    u = conjugate(b,inverse(c))
    v = conjugate(u,inverse(d))
    stem,local = ROWS["2"]
    assert local == [-3,2,4,2,4,3]
    assert transport(stem + [-3])[3:5] == [conjugate(a,inverse(c)),v]
    stem,local = ROWS["3"]
    assert local == [2,4,2,4]
    marked = transport(stem)[1:3]
    assert [conjugate(w,inverse(a)) for w in marked] == [conjugate(d,free(b,c)),c]
    stem,local = ROWS["4"]
    assert local == [1,5,1,5]
    assert transport(stem)[:2] == [a,c]
    print("first/second node discs and each required free word verified (lassos 2,3,4)")


if __name__ == "__main__":
    check_discriminants()
    check_markings(Path(sys.argv[1]) if len(sys.argv)>1 else None)
