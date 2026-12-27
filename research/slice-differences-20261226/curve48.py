"""G1962-G1967. Exact graded interpolation on finite pullbacks."""
from itertools import product
from math import comb, gcd
from functools import cache
from collections import Counter
from sympy import Poly, QQ, Rational, symbols, prod, expand, Matrix

x, y, t, w = symbols("x y t w")


def grid(n):
    # H=(prod(x-h*y),y^2), gamma=(0,t^2).
    # In the section t=1, all coordinates are rational.
    pairs = [(h*s, s) for h, s in product(range(1, n+1), (-1, 1))]
    F = prod(x-h*y for h in range(1, n+1))
    J = 2*y*F.diff(x)
    for X, Y in pairs:
        assert F.subs({x: X*t, y: Y*t}) == 0
        f = Poly(J.subs({x: X*t, y: Y*t}), t)
        assert f.monoms() == [(n,)]
    allpts = (1 << (2*n))-1
    matrices = [Matrix([[X**i * Y**j for i in range(d+1) for j in range(d+1-i)]
                        for X,Y in pairs]) for d in range(n+1)]
    @cache
    def ranks(mask):
        ids = [i for i in range(2*n) if mask >> i & 1]
        out = []
        for M in matrices:
            if out and out[-1] == len(ids):
                out.append(len(ids))
            else:
                out.append(M[ids, :].rank())
        assert out[-1] == len(ids)
        return out
    def sep(mask, pt):
        assert not (mask & pt)
        return next(d for d, (r, s) in enumerate(zip(ranks(mask), ranks(mask|pt))) if r<s)
    counts = Counter()
    for mask in range(1, allpts+1):
        other = allpts ^ mask
        delta = sum(mask.bit_count()-r for r in ranks(mask))
        tau = sum(i+j-k for i,j,k in zip(ranks(mask),ranks(other),ranks(allpts)))
        assert n*mask.bit_count() == 2*delta+tau
        C = A = 0
        for i in range(2*n):
            pt = 1 << i
            if pt & mask:
                c = sep(mask ^ pt, pt)
                a = sep(other, pt)
                assert c+a == n
                C += c
                A += a
        assert A-tau == 2*delta-C >= 0
        counts[A-tau] += 1
        if n == 2 and mask.bit_count() == 3:
            assert (C,A,delta,tau) == (3,3,2,2)
    print("rational grid", n, "by difference", sorted(counts.items()))


def thick():
    count = 0
    for e,r in product(range(2,10),range(2,10)):
        P = Poly(sum(Rational((-1)**j*comb(e-1,j),r*j+1)*w**(r*j+1)
                     for j in range(e)), w, domain=QQ)
        assert P.diff() == Poly((1-w**r)**(e-1),w,domain=QQ)
        assert P.eval(1) == prod(Rational(i*r, i*r+1) for i in range(1,e))
        R = (P-P.eval(1)).exquo(Poly((w-1)**e,w,domain=QQ))
        b = (r-1)*(e-1)
        assert R.degree() == b and R.gcd(R.diff()).degree() == 0
        assert R.gcd(P.diff()).degree() == 0
        for h in range(1,b+1):
            assert h*r*(e-1) == h*(h-1)+h*(b+e-h)
            count += 1
    print("thick: simple residual roots and size checks", count)


def binomial():
    count = 0
    for e,I in product(range(2,61),range(1,101)):
        d = gcd(e,I)
        k,l = e//d, I//d
        # The missing nonnegative degrees of a single plane monomial branch.
        # For each residue mod k, the least available one is j*l for j<k.
        gaps = sum(j*l//k for j in range(k))
        for h in range(1,d+1):
            delta = h*gaps+comb(h,2)*k*l
            tau = h*(d-h)*k*l
            assert h*(e-1)*l == h*(k-1)+2*delta+tau
            count += 1
    print("binomial: gaps, intersection lengths and sizes",count)


def adjugate():
    # G1962b is a universal identity over the integers.
    a,b,X,Y = symbols("a b X Y")
    M = Matrix([[X-a*y,a*x],[-b*y,Y+b*x]])
    assert expand(M.det() - (X*Y+b*x*X-a*y*Y)) == 0
    print("adjugate determinant identity OK")


if __name__ == "__main__":
    adjugate()
    for n in range(2,6):
        grid(n)
    thick()
    binomial()
