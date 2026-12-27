"""G195f. Independent reconstruction of G190 without common tangent bounds."""
from itertools import combinations, combinations_with_replacement, permutations, product


def dot(v, w):
    return sum(a*b for a, b in zip(v, w))


def axes(rank):
    """Entries are (l,s,delta,vector). Order the four simple cubic centers first."""
    rows = []
    for ell in range(1, 6):
        for double in range(2*ell+1):
            weight = 6*ell - 2*double
            for shape in combinations_with_replacement(range(weight+1), 4):
                if sum(shape) != weight:
                    continue
                for simple in set(permutations(shape)):
                    if rank == 3 and simple[0]+simple[1] != 2*ell:
                        continue
                    v = (double,) + simple + ((2*ell-double,) if rank == 4 else ())
                    genus = 1 + 3*ell*(ell-1) - (dot(v, v)-sum(v))//2
                    if genus < 0 or (ell == 1 and genus != 0):
                        continue
                    if ell in (2, 3, 5):
                        index, left = divmod(2*genus + ell - 1, ell - 1)
                        if left or index % ell == 0:
                            continue
                    for s in range(1, 5//ell+1):
                        rows.append((ell, s, genus, v))
    return sorted(rows)


def meet(x, y):
    return 6*x[0]*y[0] - dot(x[3], y[3])


def pair_allowed(x, y):
    i, _, dx, _ = x
    j, _, dy, _ = y
    m = meet(x, y)
    assert i <= j
    if m <= 0:
        return False
    if i == 1 and 2*dy < (j-1)*(m-1):
        return False
    if (i, j) == (2, 3) and m > min(6*dx+3, 2*dy+2):
        return False
    return True


def triples_allowed(rows):
    for x, y, z in combinations(rows, 3):
        # Multiply the normalized contacts by the common denominator.
        values = sorted([meet(x, y)*z[0], meet(y, z)*x[0], meet(z, x)*y[0]])
        if values[0] != values[1]:
            return False
    return True


def configurations(pool, capacity, weight=5, start=0):
    if weight == 0:
        yield ()
    elif capacity:
        for i in range(start, len(pool)):
            x = pool[i]
            cost = x[0]*x[1]
            if cost <= weight:
                for tail in configurations(pool, capacity-1, weight-cost, i):
                    if all(pair_allowed(x, y) for y in tail):
                        yield (x,) + tail


def local(s):
    # At most three exceptional curves. Entries are (count, U.D, U.K).
    yield (0, 0, 0)
    if s == 2:
        for i in range(1, 4):
            yield (i, i, 0)
    elif s == 3:
        yield (2, 2, 0)
    elif s == 4:
        yield (3, 3, 0)
        for i in range(1, 4):
            for j in range(i+1):
                yield (i, i+j, i-j)


def finite_allowed(rank, rows, correction):
    if sum(x[1] for x in rows) > 8-rank:
        return False
    for terms in product(*(local(x[1]) for x in rows)):
        if len(rows) + sum(t[0] for t in terms) > rank:
            continue
        if sum(t[2] for t in terms) != sum(correction):
            continue
        if all(t[1] == -dot(x[3], correction) for x, t in zip(rows, terms)):
            return True
    return False


def representative(rank, rows, correction):
    assert len(rows) <= 2 and (len(rows) == 1 or rows[0][0] < rows[1][0])
    # Permute together centers carrying equal (mu, nu).
    vectors = [x[3] for x in rows] + [correction]
    columns = list(zip(*vectors))
    for i, j in ([(1, 3), (3, 5)] if rank == 3 else [(1, 5)]):
        columns[i:j] = sorted(columns[i:j], reverse=True)
    vectors = tuple(zip(*columns))
    types = tuple((x[0], x[1], x[2], 6*x[0]**2-dot(x[3], x[3])) for x in rows)
    degree = meet(*rows) if len(rows) == 2 else None
    return types, degree, vectors


def run(rank):
    full = (7, 5, 5, 3, 3) if rank == 3 else (9, 3, 3, 3, 3, 1)
    result = set()
    prior = accepted = 0
    for rows in configurations(axes(rank), rank):
        correction = tuple(f-sum(x[1]*x[3][i] for x in rows)
                           for i, f in enumerate(full))
        if not finite_allowed(rank, rows, correction):
            continue
        prior += 1
        if triples_allowed(rows):
            accepted += 1
            result.add(representative(rank, rows, correction))
    print("G195f rank", rank, "before triples", prior, "after", accepted)
    for data in sorted(result):
        print(data)
    return prior, accepted, result


if __name__ == "__main__":
    z = (0,)*5
    v = (2, 1, 1, 0, 0)
    assert run(3) == (3, 2, {
        (((5, 1, 14, 33),), None, ((7, 5, 5, 3, 3), z)),
        (((1, 1, 0, 0), (4, 1, 9, 21)), 6, (v, (5, 4, 4, 3, 3), z))})
    z += (0,)
    v += (0,)
    assert run(4) == (66, 30, {
        (((1, 1, 0, 0), (4, 1, 8, 20)), 6, (v, (7, 2, 2, 3, 3, 1), z)),
        (((1, 2, 0, 0), (3, 1, 4, 10)), 5,
         (v, (5, 2, 1, 3, 2, 1), (0, -1, 0, 0, 1, 0)))})
