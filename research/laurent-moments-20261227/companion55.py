"""Exact checks over Q for G2781-2790. No floating approximations."""
from collections import Counter
from math import comb, gcd
from sympy import Poly, QQ, Rational, symbols

x = symbols("x")
X = Poly(x, x, domain=QQ)
one = X**0


def data(q, j):
    C = sum(Rational((-1)**i*comb(j, i), q*i-1) for i in range(j+1))
    total = sum((X**(q*i)-X)*Rational((-1)**i*comb(j, i), q*i-1)
                for i in range(j+1))
    assert C < 0
    assert X*total.diff()-total == (1-X**q)**j
    P = total.exquo((X-1)**(j+1))
    assert P.degree() == (q-1)*j-1
    assert P.eval(0) and P.eval(1)
    assert P.gcd(X**q-1) == one
    assert P.gcd(P.diff()) == one
    return total, P, C


def check(q, l):
    D, b, c = (q-1)*(l+1), q*(l+1)-1, q*l-1
    L, M, C = data(q, l)
    H, N, B = data(q, l+1)
    assert b*H == (b+1)*L+(1-X**q)**(l+1)
    assert b*B == (b+1)*C
    den = (X-1)*N
    assert den.degree() == D and M.degree() == D-q
    assert M.gcd(den) == one
    assert ((b+1)*M-b*den)*(X-1)**(l+1) == -(1-X**q)**(l+1)
    assert M.eval(0) == den.eval(0)
    assert M.diff().eval(0)-den.diff().eval(0) == (C-B)*den.eval(0)
    W = (X**q-1).exquo(X-1)
    znum = -W*M
    assert znum.gcd(N) == one
    assert znum.eval(1)*(l+1) == N.eval(1)*(l+2)
    assert znum.LC()*c == N.LC()*b
    cross = (znum-N).exquo(X)
    assert cross.degree() == D-2
    assert cross.gcd(cross.diff()) == one
    assert cross.gcd(W*den*X*M) == one
    # Direct derivative including every finite critical point and multiplicity.
    det = M.diff()*den-M*den.diff()
    assert det.monic() == (W**l*cross).monic()
    assert det.degree() == 2*D-q-1
    # Distinct values 1/(1-x^q) on the cross roots:
    # all x^q images are simple, by the squarefree resultant criterion.
    if D > 2 and D <= 46:
        y = symbols("y")
        v = Poly(cross.as_expr(), x, y).resultant(Poly(y-x**q, x, y))
        assert v.degree() == D-2 and v.gcd(v.diff()).degree() == 0
        assert v.eval(1) and v.eval(Rational(-1, b))
    genus2 = (q-1)*(2*D-q-2)
    assert genus2-2 == -2*D+q*((q-1)*l+D-2)
    table = [(1,1), (D-1,-b), (D-q,c), (q*(q-1),l), (q*(D-2),1)]
    assert sum(num*val for num, val in table) == 0
    assert (D-q)*c % 2 == (l+1) % 2
    for a in range(1, 33):
        gt = 2+a*(genus2-2)+sum(num*(a-gcd(a, val)) for num, val in table)
        assert gt >= 0 and gt % 2 == 0
        # Direct degree minus cycle counts at s=0, infinity, and finite branch values.
        zero = (D-q)*gcd(a, c)+q*a
        inf = 1+(D-1)*gcd(a, b)
        star = (q-1)*gcd(a,l)
        other = (D-2)*a+1
        assert gt == 2-zero-inf+q*(a*D-star)+q*(D-2)*(a*D-other)
        if D == 2:
            assert gt == 2*a-1-gcd(3,a)
    return D, genus2//2


if __name__ == "__main__":
    cases = [check(q, l) for q in range(2, 9) for l in range(1, 10)]
    print("q=2..8 l=1..9. Orders and derivatives", len(cases),
          "resultants", sum(2 < D <= 46 for D,_ in cases))
    print("Largest (degree, genus)", max(cases))
    print("Kummer genus and branch sums", 32*len(cases))
    # Direct additive subgroup closure of the exceptional two-label kernel.
    count = Counter()
    for a in range(1, 103):
        H = {((i-j) % a, (i+3*j) % a) for i in range(a) for j in range(a)}
        assert H == {(r,s) for r in range(a) for s in range(a)
                     if (r-s) % gcd(a,4) == 0}
        count[gcd(a,4)] += 1
    print("Two labels: kernel indices", sorted(count.items()))
