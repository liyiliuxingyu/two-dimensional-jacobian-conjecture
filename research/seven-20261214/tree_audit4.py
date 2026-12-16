"""A6--A7: exact three-level trees. Local finite maps only.

Run with Python 3, no external packages. The first computation uses
the weighted expansion at infinity, the other the original z-recurrence.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


@lru_cache(None)
def choose(x, n):
    if n == 0:
        return Q(1)
    return choose(x, n-1)*(x+1-n)/n


def candidates():
    out = []
    for e in range(2, 29):
        for c in range(15, 2*e-6, 2):
            first = Q(e, 7+c)
            if first.denominator > 2:
                continue
            for j in range(14, c, 4):
                second = first + 2*first*(c-j)/(6+j)
                if (first.denominator*second).denominator > 2:
                    continue
                N = lcm(first.denominator, second.denominator)
                for b in range(12, j, 8):
                    T2 = 4*(first+second)
                    last = second + T2*(j-b)/(8+2*b)
                    if (N*last).denominator <= 2:
                        out.append((e, b, j, c, first, second, last))
    expected = [(28, b, 38, 49, Q(1, 2), Q(3, 4), last)
                for b, last in [(20, Q(21, 8)), (36, Q(7, 8))]]
    assert out == expected
    for row in out:
        print("candidate", *row)


def solve(b):
    d, u = {20: (9, 1), 36: (2, 0)}[b]
    q = (b+4)//8
    alpha = choose(Q(b, 8), q)
    beta, gamma = choose(Q(19, 2), 10), -choose(Q(19, 2), 11)
    f1, f3, f5, f7 = [(-1)**i*choose(Q(49, 2), i) for i in range(25, 29)]
    K = f1-2*f3+f5
    Kp = f7-3*f5+3*f3-f1
    assert K != 0 and Kp/K == -Q(55, 56)
    H = {b: Q(1), 38: -alpha/beta, 49: -alpha*(1-gamma/beta)/K}
    W = [Q(1)]+[Q(0)]*5
    B = [Q(0)]*3

    def moment(w, v):
        """Coefficient of t^w Y^(-v) for z=t^2, y=tY, a=1."""
        @lru_cache(None)
        def coeff(k, h, n):
            if k:
                return sum(x*coeff(k-1, h, n-i) for i, x in enumerate(W) if i <= n)
            if h:
                return sum(x*coeff(k, h-1, n-i) for i, x in enumerate(B) if i <= n)
            return Q(int(n == 0))
        out = Q(0)
        for j, hj in H.items():
            p = Q(j, 8)
            N = w-j
            for k in range(N//d+1):
                for h in range((N-d*k)//(d+1)+1):
                    scale = hj*choose(p, k+h)*choose(k+h, h)
                    length = N-d*k-(d+1)*h
                    for i in range(length+1):
                        n = length-i
                        c = scale*choose(2*p-2*k-2*h, i)*(-1)**i*coeff(k, h, n)
                        if not c:
                            continue
                        exp = 4*p-2*i-3*k-4*h
                        r = (2*exp+i+u*k+(1-u)*h+n+v)/2
                        if r >= 0:
                            assert r.denominator == 1
                            out += c*choose(exp, int(r))*(-1)**int(r)
        return out

    for w in range(49, 54):
        v = 2-w % 2
        if w <= 51:
            B[w-49] = (moment(w, v)-moment(w, v+2))/(q*alpha)
        W[w-48] = -moment(w, v)/(q*alpha)
        assert all(moment(w, h) == 0 for h in range(v, 56-w, 2))
    assert moment(49, 7) == Kp*H[49]
    return H, W, B, Kp*H[49]


def polyadd(x, y, scale=1):
    result = dict(x)
    for k, a in y.items():
        result[k] = result.get(k, 0)+a*scale
    return {k: a for k, a in result.items() if a}


def product(x, y):
    coeff = {}
    for k, a in x.items():
        for j, b in y.items():
            coeff[k+j] = coeff.get(k+j, 0)+a*b
    return {k: a for k, a in coeff.items() if a}


def check(b, H, W, B, lead):
    """Use Laurent polynomials in y with integer z-index, without weighting."""
    # f = ((y^2-z)^2-y z^2)^2 + corrections
    base = [{4: 1}, {2: -2}, {0: 1, 1: -1}]
    f = [{} for _ in range(10)]
    for i, h in enumerate(base):
        for j, k in enumerate(base):
            f[i+j] = polyadd(f[i+j], product(h, k))
    s, u = {20: (7, 1), 36: (4, 0)}[b]
    for i, x in enumerate(W):
        f[s] = polyadd(f[s], {u+i+2: x})
        f[s+1] = polyadd(f[s+1], {u+i: -x})
    for i, x in enumerate(B):
        f[s+1+u] = polyadd(f[s+1+u], {1-u+i: x})
    assert f[0] == {8: 1}
    q = [{} for _ in range(29)]
    for j, hj in H.items():
        seq = [{j: hj}]
        for n in range(1, 29):
            # f*d_z(f^p)=p*f_z*f^p, p=j/8.
            coeff = {}
            for k in range(1, min(n+1, len(f))):
                scale = (1+Q(j, 8))*k/n - 1
                coeff = polyadd(coeff, product(f[k], seq[n-k]), scale)
            seq.append({r-8: a for r, a in coeff.items()})
        for i in range(29):
            q[i] = polyadd(q[i], seq[i])
    assert all(min(x, default=0) >= 0 for x in q[:28])
    assert min(q[28]) == -7 and q[28][-7] == lead != 0
    g = q[:28]
    def dy(x):
        return {r-1: r*a for r, a in x.items() if r}
    jac = [{} for _ in range(len(f)+len(g)-2)]
    for i, a in enumerate(f):
        for j, h in enumerate(g):
            if i:
                jac[i+j-1] = polyadd(jac[i+j-1], product(a, dy(h)), i)
            if j:
                jac[i+j-1] = polyadd(jac[i+j-1], product(dy(a), h), -j)
    assert not any(jac[:27]) and jac[27][0] == 224*lead
    print("b =", b, "H38 =", H[38], "H49 =", H[49])
    print(" W =", *W)
    print(" B =", *B)
    print(" leading pole =", lead, "V(0) =", jac[27][0],
          "terms in g =", sum(map(len, g)))
    return f, g


if __name__ == "__main__":
    candidates()
    for b in (20, 36):
        check(b, *solve(b))
    print("Both polynomial examples and full Jacobians checked over QQ.")
