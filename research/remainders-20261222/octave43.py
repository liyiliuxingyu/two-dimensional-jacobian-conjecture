"""Exact homogeneous obstruction for the octic and the cubic, G1570-1574."""
import sympy as sp


def bracket(d, m, f, g, n):
    # Homogeneous degrees d,m. List coefficients in ascending powers of u.
    a = [0]*n
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            if 0 <= i+j-1 < n:
                a[i+j-1] += (m*i-d*j)*x*y
            elif (m*i-d*j) and x and y:
                raise ValueError((d, m, i, j))
    return a


def column(d, H, i):
    return bracket(d, 3, [0]*i+[1], H, d+2)


def top():
    t = sp.Symbol("t")
    g = sp.Poly(405*t**3-270*t**2+63*t-5, t)
    H = [0, t, 1, 1]
    mat = sp.Matrix([column(8, H, j) for j in range(9)] + [[0, 0, 1]+[0]*7]).T
    det = sp.factor(mat.det(method="domain-ge"))
    assert sp.expand(det-179200*t**2*g.as_expr()) == 0
    assert g.is_irreducible
    print("A=1, determinant", det, "cubic irreducible over Q")
    return g


def eliminate(field, cols, rhs):
    M = [[field.convert(x) for x in row] for row in zip(*cols, rhs)]
    for j in range(len(cols)):
        k = next(k for k in range(j, len(M)) if M[k][j])
        M[j], M[k] = M[k], M[j]
        q = M[j][j]
        M[j] = [x/q for x in M[j]]
        for i in range(len(M)):
            if i != j and M[i][j]:
                c = M[i][j]
                M[i] = [x-c*y for x, y in zip(M[i], M[j])]
    return [row[-1] for row in M[:len(cols)]], [row[-1] for row in M[len(cols):]]


def verify(A, B, field, C, mod=False):
    # No unknown directions left after fixing C and suppressing P_6's top coefficient.
    Q = [[0, B, A, 1], [0, 0, C], [0, 0]]
    P = []
    for k in range(3 if A == 0 else 6):
        d = 8-k
        n = d+2
        length = d+1-int(d % 3 == 0)
        cols = [column(d, Q[0], i) for i in range(length)]
        if k == 1:
            cols.append(bracket(8, 2, P[0], [0, 1], n))
        if k == 2:
            cols.append(bracket(8, 1, P[0], [0, 1], n))
            cols.append(bracket(8, 1, P[0], [-B], n))
            cols[-1][1] += 2
        if k in (3, 4):
            cols.append([0, 2]+[0]*(n-2))
        rhs = [0]*n
        if k == 0:
            rhs[2] = 1
        if k == 5:
            rhs[0] = a*a
        for j in range(1, min(k, 2)+1):
            val = bracket(d+j, 3-j, P[k-j], Q[j], n)
            rhs = [x-y for x, y in zip(rhs, val)]
        sol, rem = eliminate(field, cols, rhs)
        if mod:
            print("mod 71", k, "parameters", [int(x) for x in sol[length:]],
                  "residual", [int(x) for x in rem])
        else:
            print("layer", k, "rows", n, "rank", len(cols),
                  "nonzero residuals", sum(bool(r) for r in rem))
        if k == 5 and C:
            assert A and any(rem)
            if mod:
                assert list(map(int, rem)) == [7, 19]
            return
        assert not any(rem)
        P.append(sol[:length])
        if k == 1:
            Q[1][1] = sol[-1]
        elif k == 2:
            E, a = sol[-2:]
            Q[2] = [-B*a, E]
            if not A:
                assert not E and not a
                print("Q_u(0,0) = Q_z(0,0) = 0")
                return
        elif k == 3:
            b = sol[-1]
            if not C:
                assert not b
                print("b = 0")
                return
    raise AssertionError


if __name__ == "__main__":
    assert __debug__
    g = top()
    K = sp.QQ.alg_field_from_poly(g)
    t0 = K.unit
    assert not 405*t0**3-270*t0**2+63*t0-5
    for choice in (0, 1):
        print("A=0, B=1, C=", choice)
        verify(0, 1, sp.QQ, choice)
        print("A=1, cubic B, C=", choice)
        verify(1, t0, K, choice)
    assert g.eval(47) % 71 == 0
    verify(1, 47, sp.GF(71), 1, True)
