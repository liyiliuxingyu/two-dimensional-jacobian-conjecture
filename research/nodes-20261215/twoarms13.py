"""G189d. Separate the two special fibers after two boundary contractions."""
from fractions import Fraction as Q
from pathlib import Path
import sys
from sympy import Matrix

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "seven-20261215"))
from fifth10 import prev, details
from dual13 import side, graph, projection


def contract(G, i):
    assert G[i, i] == -1
    rows = [j for j in range(G.rows) if i != j]
    v = G.extract(rows, [i])
    return G.extract(rows, rows) + v*v.T


def main():
    row = sorted(prev.coarse(5))[15]
    assert row[:4] == (3, 2, 8, 10)
    z, = [z for z, s, g, k in details(5, row)
          if not k and len(z) == 2 and z[0][2][2] == 5]
    left, right = [side(3, 2, t) for t in z]
    assert left == (6, 5, -1, [[-2], [-2]])
    assert right == (4, 3, -1, [[-2, -2]])
    assert Q(6, 6) + Q(6, 4) == Q(5, 2)
    assert 10 - 4 - 1 + 72 - 60 - (15-8+1)//2 == 13
    G = graph(2, left, right)
    assert projection(G) == 2
    T = contract(contract(G, 2), 4)
    assert T == Matrix([[-1, 1, 1, 1, 0], [1, 0, 0, 0, 1],
                        [1, 0, -2, 0, 0], [1, 0, 0, -2, 0], [0, 1, 0, 0, -1]])
    assert 9 - 4 - 2 - (2+4-T.rows) == projection(G)
    print("G189d n=1 b_R=13, n=2 b_R=1 and K^2=K_B^2=2")


if __name__ == "__main__":
    main()
