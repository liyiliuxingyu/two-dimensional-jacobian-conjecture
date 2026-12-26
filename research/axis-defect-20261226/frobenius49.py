"""G2091-97. Certificates for P_g only. No assertion that g is bounded."""
from math import comb, isqrt
from functools import cache
from flint import nmod_poly as P
from sympy import Poly, Rational, Matrix, Symbol

# g, no fixed point, one fixed point and one long cycle, small isolated cycle
witnesses = """
3 17 29 31
5 41 61 37
7 41 433 37
9 83 139 47
11 59 103 59
13 67 239 67
15 79 461 109
17 109 227 103
19 97 421 131
21 127 1151 149
23 163 263 137
25 131 521 199
27 149 521 233
29 149 331 229
31 163 317 157
33 193 503 173
35 181 569 283
37 211 631 193
39 211 751 269
41 211 373 239
43 227 541 223
45 227 4157 283
47 251 353 281
49 251 3821 251
51 257 1451 331
53 269 727 271
55 277 1709 277
57 317 3631 307
59 313 401 523
61 307 317 449
63 347 2239 457
65 353 1409 331
67 337 617 353
69 347 7207 379
71 373 2003 419
73 367 4987 449
75 379 2297 409
77 397 1471 547
79 409 953 397
81 419 6619 599
83 421 1543 491
85 439 877 463
87 443 6367 569
89 461 1987 557
91 461 1087 823
93 467 3371 499
95 479 1523 647
97 491 1361 557
99 509 12713 571
101 547 2903 601
"""


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def integral_at_one(g, p):
    x = P([0, 1], p)
    a = [0]*(5*g+2)
    for i in range(6):
        j = g*i+1
        a[j] = (-1)**i*comb(5, i)*pow(j, -1, p) % p
    a[0] = -sum(a) % p
    J = P(a, p)
    assert J.derivative() == (1-x**g)**5
    q, r = divmod(J, (x-1)**6)
    assert not r and q.degree() == 5*(g-1)
    assert q.gcd(q.derivative()).degree() == 0
    return q


@cache
def pattern(g, p):
    assert p > 5*g+1 and prime(p)
    x = P([0, 1], p)
    f = integral_at_one(g, p)
    c, factors = f.factor()
    result = P([int(c)], p)
    ranks = []
    for h, mult in factors:
        assert mult == 1
        d = h.degree()
        result *= h
        # Verify each factor independently. Its irreducible divisors have
        # degrees dividing d, but none has degree dividing d/q for q|d prime.
        assert x.pow_mod(p**d, h) == x % h
        for q in range(2, d+1):
            if d % q == 0 and prime(q):
                assert h.gcd(x.pow_mod(p**(d//q), h)-x).degree() == 0
        ranks.append(d)
    assert result == f
    return sorted(ranks)


def missing(g):
    # Last t columns in the prescribed weight order. Test the kernel
    # consisting of multiples of the polynomial vanishing at all rows.
    n = 5*g+1
    c = n//4
    assert 4*c == n
    w = Symbol("w")
    J = Poly(sum((-1)**i*comb(5,i)*Rational(1,i*g+1)*(w**(i*g+1)-1)
                 for i in range(6)), w).monic()
    order = sorted(range(n), key=lambda i: (i-g*((i>=c)+(i>=3*c)), i))
    out = []
    for t in range(1,7):
        base = J.exquo(Poly((w-1)**t, w))
        out.append(Matrix([[base.nth(i-j) if i>=j else 0 for j in range(t)]
                          for i in order[-t:]]).det())
    assert all(out)
    print("omitted-column determinants", g, out)


def main():
    for g in (3,7,11,15):
        missing(g)
    gs = []
    for row in witnesses.strip().splitlines():
        g, p, q, r = map(int, row.split())
        gs.append(g)
        a, b, c = (pattern(g, z) for z in (p,q,r))
        assert 1 not in a and b == [1, 5*g-6]
        k = next(k for k in (2,3) if k in c and sum(j % k == 0 for j in c)==1)
        print("g",g,"patterns",p,a,q,b,r,c,"isolated",k)
    assert gs == list(range(3, 102, 2))
    print("verified",len(gs),"odd g in [3,101], distinct pairs",pattern.cache_info().currsize)


if __name__ == "__main__":
    main()
