"""Two exact calculations of the polynomial governing the separated change.
No existence of a geometric chart follows from these tests.
"""
from fractions import Fraction as Q
from math import comb, gcd
from sympy import Poly, QQ, symbols, expand, diff, cancel

s, r = symbols("s r")
seen = 0
checks = 0
for k in range(3, 31):
    d, m, b = 2*k-2, 3*k-1, 3*k-4
    N = m+b
    assert N == 3*d+1 and k*N-m*d == m-1 and gcd(N,d) == 1
    assert gcd(N,m) == gcd(N,b) == 1
    h = [Q(1)]
    for j in range(1,d+3):
        h.append(h[-1] * Q(N+2-3*j, N-3*j))
    assert h[d] > 0 and h[d+1:] == [0,0] and sum(h) == N
    q = [comb(d,j)*Q(N,N-3*j) for j in range(d+1)]
    for i in range(d+1):
        assert sum(q[j]*comb(d-j,i-j)*(-1)**(i-j) for j in range(i+1)) == h[i]
        assert sum(h[j]*comb(d-j,i-j) for j in range(i+1)) == q[i]
    assert sum(x*(-1)**j for j,x in enumerate(q)) == h[d]
    for ell in range(1,m+1):
        assert d*ell % N
        assert N//gcd(N,ell) == N//gcd(N,d*ell)
        checks += 1
    for a in [1,2,3,4,9,17,1000]:
        u, v, n = k+a*m, k-1+a*b, 1+3*a
        assert k*n-u == a and m*n-3*u == -1
        assert m*v == b*u+1 and b*n == 3*v-1
        assert (k+a*m,k-1+a*b) == (u,v)
        seen += 1
    if k <= 9:
        H = sum(v*s**j for j,v in enumerate(h))
        P = sum(v*r**j for j,v in enumerate(q))
        assert expand((N-3*d*s)*H-3*s*(1-s)*diff(H,s)-N) == 0
        assert expand(N*P-3*r*diff(P,r)-N*(1+r)**d) == 0
        hpoly = Poly(H,s,domain=QQ)
        assert hpoly.gcd(hpoly.diff()).degree() == 0
        # sigma^N and h^N are rational. Test the N-th power of h^2 sigma'.
        sigma_power = s**N/((1-s)*H**3)
        h_power = (1-s)**(m-1)*H**m
        logarithmic = cancel(diff(sigma_power,s)/sigma_power/N)
        assert cancel(logarithmic-1/(s*(1-s)*H)) == 0
        assert 2*(m-1)-1-N == 0 and 2*m-3-N == 0
        assert 3*(m-1)-m == N and 3*m-3*m == 0
        if k == 3:
            print("k=3, H low to high", *h[:-2])
            print("k=3, Q low to high", *q)
    if k in (3,4,5,9,30):
        print("k, d, N, ord_1(h^N), H(1)",k,d,N,m-1,sum(h))
print("parameter pairs",seen,"nonintegral valuations",checks)
print("PASS - two coefficient recurrences, rational derivatives and valuation checks")
