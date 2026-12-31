"""Independent reductions in the finite critical algebra, G5964--5966."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd

# Keys are x,z,s exponents. All arithmetic is over the rationals.
def add(P, key, value):
    P[key] = P.get(key, 0) + value
    if not P[key]:
        del P[key]


def check(q, m, cs):
    Q = {m-2: 3, 1: -1, 0: 2}
    assert all(0 < j < q-1 and q*i+j*m < q*m for i,j in cs)
    w0 = max(F(i, q-j) for i,j in cs)
    w = w0 + F(1, 4*q**3)
    assert w < F(m, q)
    ell, b = max(cs, key=lambda k: k[0]+k[1]*w)
    assert ell > 0 and all(i+j*w < ell+b*w for i,j in cs if (i,j) != (ell,b))
    top = (m*(1-F(b, q))-ell)*cs[ell,b]
    rx = {(0,0,1): -1}
    for i,c in Q.items():
        add(rx, (i,0,0), -c)
    rz = {}
    for (i,j), c in cs.items():
        add(rx, (i,j,0), (1-F(j,q))*c)
        add(rz, (i,j-1,0), -F(j,q)*c)

    @lru_cache(None)
    def red(i, j, k):
        if i >= m:
            i -= m
            rule = rx
        elif j >= q-1:
            j -= q-1
            rule = rz
        else:
            return {(i,j,k): 1}
        out = {}
        for (u,v,h), c in rule.items():
            for key, d in red(i+u, j+v, k+h).items():
                add(out, key, c*d)
        return out

    def mul(A, B):
        out = {}
        for (i,j,k), c in A.items():
            for (u,v,h), d in B.items():
                for key, e in red(i+u, j+v, k+h).items():
                    add(out, key, c*d*e)
        return out

    def at(P, r):
        return {(i,j,0): c for (i,j,k), c in P.items() if k == r}

    one, x = {(0,0,0): 1}, {(1,0,0): 1}
    U = {(m-1,0,0): m}
    for i,c in Q.items():
        if i:
            add(U,(i-1,0,0), i*c)
    for (i,j), c in cs.items():
        if i:
            add(U,(i-1,j,0), -i*c)
    W = mul(x,U)
    add(W,(0,0,1),m)
    xW, W2 = mul(x,W), mul(W,W)
    assert all(k == 0 for i,j,k in xW)
    assert set(at(mul(x,W2),2)) <= set(one)
    A1, V = at(mul(U,U),1), at(mul(U,W),1)
    rows = [(ell+1,b), (ell,b), (m-1,0), (ell-1,b), (m-2,0), (1,0), (0,0)]
    cols = [xW,W,U,V,A1,x,one]
    diag = [top,top,m,-m*top,-m*m,1,1]
    for i,(u,v) in enumerate(rows):
        assert cols[i][u,v,0] == diag[i] != 0
        assert all((u,v,0) not in col for col in cols[i+1:])
    return max(cs, key=lambda k: k[0]+k[1]*F(m,q))[0] == 0


total = hidden = 0
for q in range(3, 12):
    cnt = bad = 0
    for m in range(q+1, q+6):
        if gcd(q,m) != 1:
            continue
        for j in range(1, q-1):
            for i in sorted({1, ((q-j)*m-1)//q}):
                coeff = {(i,j): 2, (0,q-2): -5, (0,1): 3}
                bad += check(q,m,coeff)
                cnt += 1
    print("q",q,"cases",cnt,"constant leads before tilt",bad)
    total += cnt
    hidden += bad
print("all seven pivots exact in",total,"cases, including",hidden,"hidden leaders")
