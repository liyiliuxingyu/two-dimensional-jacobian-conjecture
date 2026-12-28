"""A8 exact sample at e=12, (r;b,j,c)=(36;54,63,73).

Power series at y=0, u=z/y**9. First solve the three difference
equations recursively, then check C8 via a separate differentiation
recurrence in u. No construction of a global Keller map is asserted.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb

if not __debug__:
    raise RuntimeError("Assertions are required")


@lru_cache(None)
def choose(x, k):
    return Q(1) if k == 0 else choose(x, k-1)*(x+1-k)/k


def diff_coeff(p, i, d):
    """The d-th forward difference of [u^i](1-u)^p."""
    return (-1)**(i+d)*choose(Q(p)+d, i+d)


p = Q(73, 9)
H = {54: Q(1), 63: Q(-96, 35), 73: Q(27, 40)/diff_coeff(p, 9, 2)}
LIMIT = 98  # Need C_i=0 up to y^(9*i-1), 1 <= i <= 11.
N = LIMIT-71


def equations():
    """Index by difference order, y exponent and monomial A^i W^k B^h."""
    eqs = [[{} for _ in range(N+1)] for _ in range(3)]
    for j, hj in H.items():
        s = Q(j, 36)
        for h in range((LIMIT-j)//9+1):
            for k in range((LIMIT-j-9*h)//8+1):
                for i in range((LIMIT-j-9*h-8*k)//2+1):
                    weight = j + 9*h + 8*k + 2*i
                    power = 4*s-4*h-3*k-2*i
                    scale = hj*choose(s, k+h)*comb(k+h, h)*choose(2*s-2*k-2*h, i)*(-1)**i
                    for d in range(3):
                        coefficient = scale*diff_coeff(power, 9, d)
                        if coefficient:
                            shift = weight-71-d
                            assert 0 <= shift <= N
                            eqs[d][shift][i, k, h] = coefficient
    return eqs


def solve():
    eqs = equations()
    x = [[Q(-1)], [Q(1)], [Q(1)]]

    @lru_cache(None)
    def coefficient(i, k, h, n):
        if i+k+h == 0:
            return Q(int(n == 0))
        ix = 0 if i else 1 if k else 2
        exps = [i, k, h]
        exps[ix] -= 1
        return sum(v*coefficient(*exps, n-j) for j, v in enumerate(x[ix]) if j <= n)

    def residual(d, n):
        return sum(a*coefficient(*exp, n-shift)
                   for shift, row in enumerate(eqs[d][:n+1]) for exp, a in row.items())

    assert all(residual(d, 0) == 0 for d in range(3))
    jac = []
    for d in range(3):
        row = []
        for j in range(3):
            row.append(sum(a*exp[j]*(-1)**(exp[0]+(j == 0)) for exp, a in eqs[d][0].items()))
        jac.append(row)

    for n in range(1, N+1):
        # When a coefficient is appended, only slots of degree >= n change.
        rhs = [-residual(d, n) for d in range(3)]
        rows = [row[:] + [b] for row, b in zip(jac, rhs)]
        for i in range(3):
            idx = next(k for k in range(i, 3) if rows[k][i])
            rows[i], rows[idx] = rows[idx], rows[i]
            rows[i] = [a/rows[i][i] for a in rows[i]]
            for j in range(3):
                if i != j:
                    rows[j] = [a-rows[j][i]*b for a, b in zip(rows[j], rows[i])]
        for v, row in zip(x, rows):
            v.append(row[-1])
        coefficient.cache_clear()
        assert all(residual(d, n) == 0 for d in range(3) if n+71+d <= LIMIT)
    return x


def add(p, q, scale=1):
    z = p.copy()
    for n, v in q.items():
        z[n] = z.get(n, 0)+scale*v
    return {n: a for n, a in z.items() if a}


def multiply(p, q, maximum):
    z = {}
    for i, x in p.items():
        for j, y in q.items():
            if i+j <= maximum:
                z[i+j] = z.get(i+j, 0)+x*y
    return {n: a for n, a in z.items() if a}


def check(A, W, B):
    # Expand X = ((1-u)^2-y^2 A)^2 + y^8 W(1-u)+y^9 B.
    base = [add({0: Q(1)}, dict(enumerate(A, 2)), -1), {0: Q(-2)}, {0: Q(1)}]
    f = [{} for _ in range(5)]
    for i, x in enumerate(base):
        for j, z in enumerate(base):
            f[i+j] = add(f[i+j], multiply(x, z, LIMIT))
    f[0] = add(add(f[0], dict(enumerate(W, 8))), dict(enumerate(B, 9)))
    f[1] = add(f[1], dict(enumerate(W, 8)), -1)
    assert f[0][0] == 1
    C = [{} for _ in range(13)]
    for j, hj in H.items():
        s, top = Q(j, 36), LIMIT-j
        # Differentiate the equation for X(0,y)^s in y first.
        coeff = {0: Q(1)}
        for n in range(1, top+1):
            coeff[n] = sum(((s+1)*i/n-1)*v*coeff[n-i] for i, v in f[0].items() if 0 < i <= n)
        seq = [coeff]
        for n in range(1, 13):
            # X*d_u(X^s)=s*X_u*X^s.
            num = {}
            for i in range(1, min(n, 4)+1):
                num = add(num, multiply(f[i], seq[n-i], top), (s+1)*i/n-1)
            coeff = {}
            for k in range(top+1):
                coeff[k] = num.get(k, 0)-sum(v*coeff[k-i] for i, v in f[0].items() if 0 < i <= k)
            seq.append(coeff)
        for i, coeff in enumerate(seq):
            C[i] = add(C[i], {j+k: v for k, v in coeff.items()}, hj)
    for i in range(1, 12):
        assert all(k >= 9*i for k in C[i])
    assert min(C[12]) == 73 and C[12][73] == H[73]*diff_coeff(p, 9, 3)
    print("A8: (36;54,63,73), m=1 e=12, H73 =", H[73])
    print("A,W,B polynomial degrees", len(A)-1, len(W)-1, len(B)-1)
    print("C8: q_1..q_11 regular; q_12 pole order 35, coefficient", C[12][73])


if __name__ == "__main__":
    check(*solve())
