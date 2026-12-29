"""Small exact wreath product tests. The actions are abstract group models."""
from math import factorial
from sympy.combinatorics import Permutation, PermutationGroup

if not __debug__:
    raise RuntimeError("Enable assertions")

b, N, top = 3, 8, 16


def cycles(*words):
    out = list(range(b*top))
    for word in words:
        assert len(set(word)) == len(word)
        for x, y in zip(word, word[1:]+word[:1]):
            assert out[x] == x
            out[x] = y
    return Permutation(out)


def pure(*columns):
    return cycles(*[tuple(b*x+i for x in columns) for i in range(b)])


def one(col, *labels):
    return cycles(tuple(b*col+i for i in labels))


# Two independent diagonal copies of A_8, 5 active columns per packet.
H = [pure(start, start+1, start+j) for start in (0, N) for j in range(2, N)]
turn = pure(0,1,2,3,4)*pure(8,9,10,11,12)
tree = pure(0, 8, 9)
r = one(0, 0, 1, 2)
pair = r*one(1, 0, 2, 1)
sw = one(0, 0, 1)*one(2, 0, 1)
odd = pure(1, 2)
sign = pure(1, 2)*one(3, 0, 1)
fixed = [b*x+i for x in (5,6,7,13,14,15) for i in range(b)]


def check(name, extra, order, divides, symmetric):
    gens = [tree, turn, pair]+extra
    assert all(g(i) == i for i in fixed for g in gens)
    G = PermutationGroup(H+gens)
    assert G.is_transitive()
    expected = order**top // divides * (factorial(top) if symmetric else factorial(top)//2)
    assert G.order() == expected
    assert all(G.contains(pure(0,1,j)) for j in range(2,top))
    assert G.contains(r) == (order == 6 or divides == 1)
    assert G.contains(odd) == (symmetric and divides == 1)
    print(name, "group order", expected, "pure odd", G.contains(odd),
          "single internal 3-cycle", G.contains(r))


check("cyclic, sum zero", [], 3, 3, False)
check("cyclic, free", [r], 3, 1, False)
check("nonregular, sign zero", [sw], 6, 2, False)
check("nonregular, sign tied", [sw, sign], 6, 2, True)
check("nonregular, free", [sw, odd, one(0,0,1)], 6, 1, True)
