"""Independent local B12 certificates by implicit series and exact integers.

Run from the repository root with Python 3 and mpmath.  The floating-point
stage only proposes rational data.  Run without -O so no checks are disabled.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys

import mpmath as mp

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

D = 10**44
N = 32
S = [pow(6 * D, k) for k in range(N + 1)]
L = 20 * S[N]
I, J = range(19, 30), range(2, 13)


def jet(p, full=False):
    """At p/D return c1..14, DF, D2F, Dc13, Dc14, all scaled by L."""
    V = [[1] + [0]*N for r in range(10)]
    for k in range(1, N + 1):
        rem = [0] * 10
        for r in range(2, 10):
            rem[r] = rem[r-1] + sum(
                V[r-1][i]*V[1][k-i] for i in range(1, k))
        a = p[k-2] * (S[k] // D) if k in J else 0
        v, leftover = divmod(a - rem[6] - (S[8]*V[2][k-8] if k >= 8 else 0), 6)
        assert not leftover and not v % 6
        for r in range(1, 10):
            V[r][k] = r*v + rem[r]
    c = [4*(5*V[9][k] + 3*S[8]*V[5][k-8])*S[N-k] for k in range(19, N+1)]
    h1 = [30*V[3][k]*S[N-k] for k in range(N+1)]
    df = [[h1[i-j] for j in J] for i in I]
    if not full:
        return c[:11], df
    # 3V/(3V^4+z^8)
    w = [1]
    for k in range(1, N+1):
        b = sum(V[4][i]*w[k-i] for i in range(1, k+1))
        w.append(V[1][k]-b-(S[8]//3*w[k-8] if k>=8 else 0))
    h2 = [15*w[k]*S[N-k] for k in range(N+1)]
    ddf = [[h2[i-j-k] if i >= j+k else 0 for j in J for k in J] for i in I]
    return c, df, ddf, [[h1[i-j] for j in J] for i in (31, 32)]


def propose(row):
    p = [round(Q(x)*D) for x in row.split()]
    assert len(p) == 11
    with mp.workdps(78):
        for _ in range(5):
            f, a = jet(p)
            dp = mp.lu_solve(mp.matrix(a), mp.matrix(f))
            p = [x-int(mp.nint(D*y)) for x,y in zip(p,dp)]
        inv = mp.inverse(mp.matrix(jet(p)[1])) * (L*D)
        y = [[int(mp.nint(inv[i,j])) for j in range(11)] for i in range(11)]
    return p, y


def norm(m):
    return max(sum(map(abs,row)) for row in m)


def mul(u,v):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*v)] for row in u]


def certify(p,y):
    assert len(p)==len(y)==11 and all(len(row)==11 for row in y)
    assert all(type(k) is int for row in [p]+y for k in row)
    assert max(map(abs,p)) < 5*D and min(map(abs,p[:2]))*1000 > D
    c,a,b,g = jet(p, True)
    err = mul(y,a)
    for i in range(11):
        err[i][i] -= D*L
    step = mul(y, [[ci] for ci in c[:11]])
    assert norm(step)*10**30 < D*L
    assert norm(err)*16 < D*L
    assert norm(y)<8*10**6*D and max(abs(r[-1]) for r in y)<2*10**6*D
    assert abs(c[12])*10**7 > L
    assert norm(mul(y,b)) < 13*10**6*D*L
    assert norm(g) < 160*L and abs(c[13])*10**4 > L


def bounds():
    rho, delta = Q(1,10**11), Q(4,10**18)
    assert (5+Q(1,2))/6 + Q(1,2)**6 + Q(1,3)**8/4 < 1
    assert 2**6-4*Q(1,3)**8 > 2
    assert Q(9,4)*2/(3*Q(1,2)**4-Q(1,3)**8)<25
    # Cauchy in z then Taylor along a unit direction in parameter space.
    lip = Q(1,16) + 13*10**6*rho
    lip += 8*10**6*sum(3**(29-j) for j in J)*Q(25,6)*rho**2/(1-2*rho)
    assert lip < Q(1,8)
    assert Q(1,10**30) + 2*10**6*delta < Q(7,8)*rho
    assert 160*rho + Q(25,72)*3**32*rho**2 < Q(1,10**7)
    print("PASS: Lipschitz < 1/8, radius = 1e-11, |delta| <= 4e-18")


def main(root):
    seeds = root/'research'/'contact-20261214'/'seeds.txt'
    rows = seeds.read_text(encoding='utf-8').splitlines()
    assert len(rows)==88
    centers = []
    for row in rows:
        p,y = propose(row)
        certify(p,y)
        centers.append(abs(p[0]))
    x = sorted(centers)
    assert min(b-a for a,b in zip(x,x[1:]))*10**4>D
    print('PASS:', len(x), 'exact center checks')
    print("PASS: |c13(p)| > 1e-7 and |c14(p)| > 1e-4, phases separated")
    bounds()


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd())
