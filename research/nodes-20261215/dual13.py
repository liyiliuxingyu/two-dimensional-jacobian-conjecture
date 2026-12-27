"""G185a-c,e. Rebuild the 14 double allocations and all their bridge lengths.
Two cases call for the separate proof G185d. Geometry is not checked by this file.
"""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import sys
from sympy import Matrix, diag

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "seven-20261215"))
from fifth10 import details, prev

# Records keyed by row and the first special local degree. Each value gives
# the second degree and the list of tests in order of the bridge length.
cases = {
    (7, 1): (6, "gggggh"),
    (7, 3): (4, "ggg"),
    (9, 1): (6, "gggHhh"),
    (9, 4): (3, "gg"),
    (9, 5): (2, "ggh"),
    (9, 2): (5, "ggp"),
    (13, 3): (5, "gh"),
    (16, 4): (4, "ii"),
    (23, 5): (4, "f"),
    (23, 2): (7, "gf"),
    (29, 2): (2, "iiiiiii"),
    (34, 2): (3, "ggggiPP"),
    (34, 3): (2, "ggggi"),
    (37, 2): (3, "ggddi"),
}


def side(p, q, z):
    alpha, beta, (t, r, f, *_) = z
    assert t == r == 1
    arms = [[-q] for i in alpha if i != q] + [[-2]*(p//j - 1) for j in beta if j != p]
    assert all(i == 1 or i == q for i in alpha)
    assert all(q % (p//j) == p//j - 1 for j in beta)
    weight = Q(sum(alpha), p*q) - 1
    for arm in arms:
        weight -= Q(1, 3) if arm == [-3] else Q(len(arm), len(arm) + 1)
    assert weight.denominator == 1
    return sum(alpha), f, int(weight), arms


def graph(n, left, right):
    _, _, x, A = left
    _, _, y, B = right
    weights = [x] + [-2]*(n-1) + [y] + sum(A+B, [])
    G = diag(*weights)
    for j in range(n):
        G[j, j+1] = G[j+1, j] = 1
    i = n + 1
    for root, arms in [(0, A), (n, B)]:
        for arm in arms:
            j = root
            for _ in arm:
                G[j, i] = G[i, j] = 1
                j = i
                i += 1
    return G


def projection(G):
    K = -2 * Matrix.ones(G.rows, 1) - G.diagonal().T
    return K.dot(G.inv()*K)


def test_tree(row, a, n, G):
    # Order on each side is alpha-arms followed by beta-arms.
    key = (row, a, n)
    if a == 1:
        d = 6 - n
        H = Matrix(list(range(6, d-1, -1)) + [3, 4, 2] + [0]*(G.rows-n-4))
        assert row == 9 or d == 0
    elif key == (9, 5, 3):
        H = Matrix([0, 1, 2, 3] + [0, 0] + [2, 1, 2, 1])
        d = 0
    else:
        assert key == (13, 3, 2)
        H = Matrix([2, 1, 0] + [1, 1, 1] + [0, 0])
        d = 0
    K = -2 * Matrix.ones(G.rows, 1) - G.diagonal().T
    Y = G*H
    Z = Y + K
    assert min(Y) == 0 and H.dot(Y) == d == -H.dot(K)
    assert all(Y[i] > 0 for i in range(G.rows) if G[i, i] == -1)
    if key == (7, 1, 6):
        assert Z[n] == 1 and Z[-4:] == [0]*4
        assert 1+2 < 5
    elif d:
        assert Z[n] == 0 and Z[-3:] == [d, d, 0]
        b_min = 6 if d == 2 else 1
        assert 3*d < d - (9 - 6 - n - b_min)
    else:
        assert Z == Matrix.zeros(G.rows, 1)


def test_fiber(a, n, G):
    if a == 5:
        assert n == 1 and G.diagonal().tolist()[0] == [-1, 0, -2, -2]
        assert projection(G) == 4
    else:
        assert (a, n) == (2, 2)
        order = [3, 0, 1, 2, 4]
        G = G.extract(order, order)
        assert G.diagonal().tolist()[0] == [-2, -1, -2, 0, -2]
        for i in (1, 0):
            assert G[i, i] == -1
            J = [j for j in range(G.rows) if j != i]
            v = G.extract(J, [i])
            G = G.extract(J, J) + v*v.T
        assert G == Matrix([[0, 1, 0], [1, 0, 1], [0, 1, -2]])
        assert projection(G) == 6


def test(row, p, q, h, m, left, right):
    M, a, _, A = left
    N, b, _, B = right
    assert (p, q) in [(3, 2), (4, 3)]
    assert h == a+b and m == M+N
    expected, methods = cases[row, a]
    cap = Q(p*q, M) + Q(p*q, N)
    assert expected == b and len(methods) < cap <= len(methods)+1
    w = p+q+1
    s = (A+B).count([-3])
    L = sum(map(len, A+B))
    for n, method in enumerate(methods, 1):
        G = graph(n, left, right)
        assert G.rows == L+n+1
        P = Matrix([[Q(M, p*q)-Q(1, n), Q(1, n)], [Q(1, n), Q(N, p*q)-Q(1, n)]])
        K = Matrix([a-Q(w*M, p*q), b-Q(w*N, p*q)])
        KB = K.dot(P.inv()*K) - Q(s, 3)
        assert KB == projection(G)
        scale = Q(a*b*n, h)
        text = ""
        if method in "gHdpi":
            for c in (a, b):
                for i in range(1, c):
                    for j in range(1, n):
                        assert not p+q-1 < Q(c*j, c-i) < scale
        if method in "gHdp":
            assert gcd(a*n, h) == 1
            j, r = divmod(b*n, h)
            R = Matrix([min(i*a, (n-i)*b) for i in range(n+1)])
            A0 = G[:n+1, :n+1]
            I = Matrix.zeros(n+1, 1)
            I[j], I[j+1] = h-r, r
            assert (A0*R+I)[1:n] == [0]*(n-1)
            assert R.dot(A0*R) == -a*b*n + r*(h-r)
            delta = Q((r-1)*(h-r-1), 2) - Q(int(R.dot(A0*R)), 2)
            assert delta == Q(a*b*n-h+1, 2)
            bR = 10-L-n + Q(3*w*h, 2) - Q(w*w*m, p*q) + Q(s, 3) - delta
            assert bR.denominator == 1
            if method == "g":
                assert bR > m-2
            elif method == "H":
                assert bR == 6 and (row, a, n) == (9, 1, 4)
            elif method == "d":
                assert row == 37 and bR == 19-4*n
            text = f"b_R={bR}"
        if method == "i":
            assert scale.denominator == 1 and scale <= p+q
            text = f"integer scale={scale}"
        if method in "pP":
            if method == "P":
                assert h <= 5
            assert KB <= 9-L-n-(m-2)
            text = f"K_B^2={KB}"
        if method in "hH":
            test_tree(row, a, n, G)
            text += " tree"
        if method == "f":
            test_fiber(a, n, G)
            text = "fiber"
        print(row, (a, b), "n", n, method, text)


def main():
    seen = set()
    for k, row in enumerate(sorted(prev.coarse(5)), 1):
        p, q, h, m = row[:4]
        for z, s, g, K in details(5, row):
            if K or len(z) != 2:
                continue
            key = (k, z[0][2][2])
            if key not in cases:
                continue
            assert key not in seen
            seen.add(key)
            test(k, p, q, h, m, *(side(p, q, t) for t in z))
    assert seen == cases.keys()
    print("G185 verified numerical inputs", len(seen), "allocations,",
          sum(len(v) for _, v in cases.values()), "bridge lengths")
    print("d = separate geometry in G185d (row 37, n=3,4)")


if __name__ == "__main__":
    main()
