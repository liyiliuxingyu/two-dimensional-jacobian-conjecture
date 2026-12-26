"""G1204--1206. Multiplication determinants with fixed orientation and finite remainders."""
import sympy as s

x, a = s.symbols("x a")
m = 6*a*(a+2)**2
n = 6*a*(a+2)*(2*a+1)**2*(a*a+2*a+3)
w = 12*a*(2*a+1)**2*(a*a+a+1)**2*(a*a+2*a+3)
g = x**3-m*x*x+n*x-w
j = s.diff(g, x)
d = 4*w-x*(m-x)**2
z = w**3*x**2*j**2-x**9*d**2
disc = -432*a**2*(a-1)**6*(2*a+1)**2*(a*a+2*a+3)*(2*a*a+4*a+3)**3
assert s.expand(s.discriminant(g, x)-disc) == 0
print("cubic discriminant verified")

P = s.Poly(g, x, domain=s.ZZ[a])
Y = s.Poly(x, x, domain=s.ZZ[a])
for i, poly in enumerate((w-x**3, z)):
    v = s.Poly(poly, x, domain=s.ZZ[a]).rem(P)
    cols = []
    for _ in range(3):
        cols.append([s.Poly(v.nth(j0), a) for j0 in range(3)])
        v = (v*Y).rem(P)
    (A, B, C), (D, E, F), (G, H, I) = cols
    res = A*(E*I-H*F)-B*(D*I-G*F)+C*(D*H-G*E)
    # Cross-check against the determinant of a quadratic in the companion matrix.
    T = s.Matrix([[0, 0, w], [1, 0, -n], [0, 1, m]])
    mat = A.as_expr()*s.eye(3)+B.as_expr()*T+C.as_expr()*T**2
    for j0, col in enumerate(cols):
        for j1, h in enumerate(col):
            assert s.Poly(mat[j1, j0], a) == h
    # The two operands in the next check have degrees 3 and at most 2.
    other = s.resultant(g, A.as_expr()+B.as_expr()*x+C.as_expr()*x**2, x)
    assert s.Poly(other, a) == res
    L = s.Poly.from_list(res.all_coeffs()[::-1], a).shift(64)
    assert min(L.all_coeffs()) > 0
    assert (res.degree(), L.degree()) == [(27, 23), (135, 119)][i]
    print("det", i+1, "degree", res.degree(), "shifted positive coefficients",
          len(L.all_coeffs()), "leading", L.LC())


def check_small(B, l):
    # Return a nonzero two by two minor (or zero if the prime is inconclusive).
    den = B*(2*B**2-8*B+5)
    if den % l == 0:
        return 0
    a0 = 2*(2*B**2-5*B+8)*pow(den, -1, l) % l
    m0, n0, w0 = [int(v.subs(a, a0)) % l for v in (m, n, w)]

    def mul(f, h):
        t = [0]*5
        for j0 in range(3):
            for j1 in range(3):
                t[j0+j1] += f[j0]*h[j1]
        for j0 in (4, 3):
            t[j0-1] += m0*t[j0]
            t[j0-2] -= n0*t[j0]
            t[j0-3] += w0*t[j0]
        return [v % l for v in t[:3]]

    def power(f, n):
        t = [1, 0, 0]
        for _ in range(n):
            t = mul(t, f)
        return t
    row = power([n0, -2*m0, 3], B-1)
    col = power([0, 1, 0], 2*B-3)
    for i in range(3):
        for j0 in range(i):
            r = (row[i]*col[j0]-row[j0]*col[i]) % l
            if r:
                return r
    return 0


l = 1000003
assert s.isprime(l)
minors = [check_small(B, l) for B in range(6, 132, 2)]
assert len(minors) == 63 and all(minors)
print("modulus", l, "nonzero minors for B=6,8,...,130")
for i in range(0, 63, 7):
    print(*minors[i:i+7])
print("Exact sign and remainder checks passed.")
