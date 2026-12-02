"""Check the actual node pair for A=3/5 and the finite H3 orbit bound.
Run inside (or pass path to) the unpacked A=3/5 certificate, Python 3.
"""
from collections import deque
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import sys


def multiply_words(*words):
    result = []
    for word in words:
        for letter in word:
            if result and result[-1] == -letter:
                result.pop()
            else:
                result.append(letter)
    return tuple(result)


def inverse_word(word):
    return tuple(-x for x in reversed(word))


def read_node_pair(root):
    path = root / 'finite_a35/exact-3_5.json'
    assert sha256(path.read_bytes()).hexdigest() == (
        '8b753a448f45f52e4b93a7c663076ed58dcfbde06cc4e469502398d335341258')
    row = next(r for r in json.loads(path.read_text())['lassos'] if r['name'] == '3')
    assert row['local'] == [2, 4, 2, 4]
    values = [(i,) for i in range(1, 7)]
    for event in row['stem']:
        i = abs(event) - 1
        x, y = values[i:i + 2]
        if event > 0:
            values[i:i + 2] = y, multiply_words(inverse_word(y), x, y)
        else:
            values[i:i + 2] = multiply_words(x, y, inverse_word(x)), x
    g = (1, 2, 4)
    assert values[1] == multiply_words(g, (5,), inverse_word(g))
    assert values[2] == (1, 4, -1)
    # (b c)b(b c)^-1=c by the single braid rewrite b c b -> c b c.
    assert multiply_words((4, 2, 4), inverse_word((2, 4))) == (4,)


def parity(permutation):
    return sum(x > y for i, x in enumerate(permutation) for y in permutation[i+1:]) % 2


def check_proper_subgroups():
    elements = [p for p in permutations(range(5)) if parity(p) == 0]
    index = {p: i for i, p in enumerate(elements)}
    mult = [[index[tuple(x[i] for i in y)] for y in elements] for x in elements]
    identity = 0
    involutions = {x for x in range(1, 60) if mult[x][x] == identity}
    assert len(involutions) == 15
    # Generate every subgroup by adjoining each possible new generator.
    trivial = frozenset([identity])
    known = {trivial}
    todo = deque([(trivial, ())])
    while todo:
        subgroup, generators = todo.popleft()
        for elt in range(1, 60):
            if elt in subgroup:
                continue
            new_generators = generators + (elt,)
            extension = set(subgroup)
            front = list(extension)
            while front:
                x = front.pop()
                for gen in new_generators:
                    y = mult[x][gen]
                    if y not in extension:
                        extension.add(y)
                        front.append(y)
            extension = frozenset(extension)
            if extension not in known:
                known.add(extension)
                todo.append((extension, new_generators))
    proper = [s for s in known if len(s) < 60]
    maximum = max(len(s & involutions) for s in proper)
    assert len(known) == 59 and maximum == 5
    print('A5 subgroups:', len(known), 'proper-subgroup involution maximum:', maximum)


if __name__ == '__main__':
    read_node_pair(Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.'))
    check_proper_subgroups()
