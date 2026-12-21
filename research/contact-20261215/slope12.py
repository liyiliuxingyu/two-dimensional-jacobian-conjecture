"""G168c,e. Enumerate valuations on the two exceptional trees, exactly."""
from itertools import product


def check(label, weights, edges, diagonal, target, axes_expected):
    # Vertices are in the column order of G168e. Strict main curves
    # are not included. Their n, a are zero and h is one.
    size = len(diagonal)
    neighbors = [set() for _ in range(size)]
    for left, right in edges:
        neighbors[left].add(right)
        neighbors[right].add(left)

    def residual(values):
        return tuple(diagonal[i]*values[i]-sum(values[j] for j in adj)
                     for i, adj in enumerate(neighbors))

    contacts = residual(weights)
    assert sorted(contacts) == [0]*(size-2)+[1, 1]
    near_cusp = next(i for i, v in enumerate(contacts) if v and weights[i] == 2)
    near_line = next(i for i, v in enumerate(contacts) if v and weights[i] == 1)
    assert diagonal[near_line] == 3

    # A positive neighboring order is at most the current order times
    # its diagonal, so these recursively computed bounds suffice.
    caps = [None]*size
    caps[near_cusp] = caps[near_line] = 2
    while True:
        old = caps.copy()
        for i, cap in enumerate(caps):
            if cap is None:
                continue
            for j in neighbors[i]:
                bound = cap*diagonal[i]
                if caps[j] is None or bound < caps[j]:
                    caps[j] = bound
        if old == caps:
            break
    assert all(c is not None for c in caps)
    while True:
        old = caps.copy()
        for i, adj in enumerate(neighbors):
            bound = diagonal[i]*caps[i] - (len(adj)-1)
            for j in adj:
                caps[j] = min(caps[j], bound)
        if old == caps:
            break
    orders = [v for v in product(*(range(1, cap+1) for cap in caps))
              if min(residual(v)) >= 0]
    assert all(all(x >= h for x, h in zip(v, weights)) for v in orders)
    raised = [v for v in orders if all(x > h or i == near_cusp
                                       for i, (x, h) in enumerate(zip(v, weights)))]
    assert raised == [target]

    # At an endpoint with a lower n/h neighbor the ratio has a pole,
    # provided the residual has no zero through their intersection.
    # The E7 short arm needs one additional order, as proved in G168e.
    n = raised[0]
    rem = residual(n)
    fixed = []
    for i, adj in enumerate(neighbors):
        variable = contacts[i] or any(
            n[j]*weights[i] != n[i]*weights[j] and rem[i]*rem[j] == 0
            for j in adj)
        fixed.append(not variable)
    assert [i for i, v in enumerate(fixed) if v] == ([size-1] if label == "E7" else [])
    a = tuple(h+x-1+int(c) for h, x, c in zip(weights, n, fixed))
    axes = tuple(b-2+d for b, d in zip(diagonal, residual(a)))
    assert axes == axes_expected
    assert sum(h*q for h, q in zip(weights, axes)) == 6
    print(label, "before", len(orders), "n", n, "a", a, "D.T", axes)


if __name__ == "__main__":
    check("E6", (3, 2, 2, 1, 2, 1), [(0, 1), (0, 2), (2, 3), (0, 4), (4, 5)],
          (2, 2, 2, 3, 2, 2), (4, 2, 3, 2, 3, 2), (1, 0, 0, 3, 0, 0))
    check("E7", (4, 3, 2, 3, 2, 1, 2),
          [(0, 1), (1, 2), (0, 3), (3, 4), (4, 5), (0, 6)],
          (2, 2, 2, 2, 2, 3, 2), (6, 4, 2, 5, 4, 2, 3), (0, 0, 0, 0, 1, 2, 1))
