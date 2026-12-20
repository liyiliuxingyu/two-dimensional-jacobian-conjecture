"""G213b. Enumerate pairs of multiplicity columns, up to permutations."""
from itertools import combinations


def cases():
    out = set()
    for n in range(5, 12):
        u = (2, 1, 1, 1, 1) + (0,) * (n - 5)
        for double in range(n):
            for rest in combinations([z for z in range(n) if z != double], 4):
                v = tuple(2 if z == double else int(z in rest) for z in range(n))
                cols = tuple(f"{a}{c}" for a, c in zip(u, v))
                if sum(a*c for a, c in zip(u, v)) != 6:
                    continue
                for j in range(n):
                    for k in range(n):
                        if u[j] != u[k] or v[j] != v[k] + 1:
                            continue
                        if any(c == "00" and z != k for z, c in enumerate(cols)):
                            continue
                        out.add((n-3, tuple(sorted(cols)), cols[j], cols[k]))
    return out


if __name__ == "__main__":
    X = ("01", "10", "11", "11", "12", "21")
    Y = ("01", "01", "10", "10", "11", "11", "22")
    rows = cases()
    assert rows == {(3, X, "11", "10"), (3, X, "12", "11"),
                    (4, ("00",)+X, "01", "00"), (4, Y, "11", "10"),
                    (5, ("00",)+Y, "01", "00")}
    for row in sorted(rows):
        print(row)
