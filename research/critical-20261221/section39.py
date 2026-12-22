"""G1185--1193. Exact truncated-series regression; not a finite proof."""
from fractions import Fraction as Q
from math import prod


def binom(x, m):
    return prod((x-j)/(j+1) for j in range(m))


def series(f, a):
    # Direct logarithmic derivative f * (f^a)' = a * f' * (f^a).
    assert f[0] == 1
    g = [Q(1)]
    for i in range(1, len(f)):
        g.append(sum((j*(1+a)-i)*f[j]*g[i-j]
                     for j in range(1, i+1))/i)
    return g


def check(u, c, H, F, lam, eta, gamma, LHp):
    B = c*u
    e0, e1, nu = Q(1, c), Q(u+1, B), c+Q(1, u)
    def C(j):
        return B**j*binom(Q(j-1, B), j)
    R = C(u+1)*e1*(e1-1)*B/C(u+2)
    shifted = (u+2)*(1+e0/u)/(u+1-e1)*(1-e0)*prod(
        1+(e0/u)/(i-e1) for i in range(2, u+1))
    assert shifted == nu*R and 0 < shifted < 2
    T = eta*H-C(u+1)*LHp
    r = [Q(1), B*H]+[Q(0)]*(u+1)
    r[u], r[u+1] = lam*F, T*F
    if u == 2:
        r[u+2] = gamma*F**2
    z0, z1 = series(r, e0), series(r, e1)
    check0 = H**(u+1)+F*(e0*(e0-1)*B*lam*H+e0*T)/C(u+1)
    extra = e1*gamma+binom(e1, 2)*lam**2 if u == 2 else 0
    eta1 = (e1*(e1-1)*B*eta+3*binom(e1, 3)*B**2*lam)/C(u+2)
    check1 = H**(u+2)+F*(eta1*H**2-R*H*LHp)+extra*F**2/C(u+2)
    assert z0[u+1]/C(u+1) == check0
    assert z1[u+2]/C(u+2) == check1
    return shifted


inputs = [(2, -3, 5, 7, 11, -13), (-1, 4, 3, -2, 1, 9),
          (0, 1, 2, 3, 4, 5), (1, 0, 2, 3, 4, 5)]
count = 0
for u in range(2, 19):
    for c in list(range(3, 14))+[31, 83]:
        for row in inputs:
            value = check(u, c, *map(Q, row))
            count += 1
        if u <= 5 and c == 3:
            print("u", u, "c", c, "nu*R", value)
print(count, "exact checks of two coefficient formulas and the product")
print("u=2 includes both extra terms; no unrestricted conclusion from the grid.")
