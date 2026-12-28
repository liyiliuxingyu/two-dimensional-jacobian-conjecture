"""G2692--2696.  All polynomials and all contact rows are exact."""
from fractions import Fraction as F
from math import gcd
from itertools import product
from flint import fmpq_poly as Poly

z = Poly([0, 1])


def make_roots(f):
    # Distinct geometric roots, grouped by order, with no splitting fields.
    assert f
    f = f / f.leading_coefficient()
    while f.degree() > 0:
        red = f.gcd(f.derivative())
        yield f // red
        f = red


def model(t, J, k, v, c, start):
    D, E, n = J*k, 1+J*k, 1+t*J*k
    A = z**v[0]*(z-1)**v[1]*(z+1)**v[2]
    g, R = sum(v), 1+k*sum(v)
    Q = start + c*(A**k).integral()
    H = ((z**t-1)**D).integral()
    F0 = Q**t-1
    P = A*F0**J
    L = H(Q)
    assert Q.derivative() == c*A**k and L.derivative() == c*P**k
    assert P.degree() == g+t*J*R and Q.degree() == R
    assert (1+k*P.degree(), P.degree()-t*J) == (n*R, n*g)
    assert L.degree() == n*R and L.gcd(F0).degree() == 0
    assert L % F0 == H(1)*Q and H(1)
    # Powers in the three possibly special directions and the residual.
    residual = F0
    rows = []
    crit, zero = 0, 0
    for value, w in zip((0, 1, -1), v):
        r = 1+k*w
        assert (Q-Q(value)) % (z-value)**r == 0
        assert (Q-Q(value)) % (z-value)**(r+1) != 0
        select = int(F0(value) == 0)
        b = w+select*J*r
        if not b:
            continue
        if select:
            residual = residual // (z-value)**r
            crit += int(w > 0)
        if not L(value):
            zero += 1
            assert (L % (z-value)**(k*b+1)) == 0
            assert (L % (z-value)**(k*b+2)) != 0
            assert (t+k)*b-(k*b+1) > 0
        rows.append((b, w, select))
    assert residual.gcd(residual.derivative()).degree() == 0
    assert residual.gcd(A).degree() == 0
    rows += [(J, 0, 1)]*residual.degree()
    assert sum(b for b, _, _ in rows) == P.degree()
    assert [h.degree() for h in make_roots(P)] == [
        sum(b >= j for b, _, _ in rows) for j in range(1, max(r[0] for r in rows)+1)]
    assert sum(1+k*w for _, w, I in rows if I) == t*R
    assert sum(w for _, w, I in rows) == g
    for b, w, I in rows:
        e = 1+k*b
        assert gcd(b, e) == 1
        assert k*P.degree()+1 == n*R
        assert k*g+F(w, b) == R-F(I*J*e, E*b)
        assert e == (1+k*w)*(E if I else 1)
    return g, n*R, len(rows), crit, zero


def main():
    data = []
    for t, J, k in product(range(2, 6), range(1, 4), range(1, 4)):
        if t*J*k < 4 or gcd(t, k) != 1:
            continue
        for v in [(0,0,0),(1,1,0),(2,0,3),(3,2,1),(2,2,2),(9,0,0)]:
            for start in (0,1,-1,2):
                data.append(model(t,J,k,v,2,start))
    print("exact models",len(data),"max (g, nR, leaves, critical selected, zero)",
          tuple(map(max, zip(*data))))
    print("multiple positive weights",sum(0 < g < 9 for g, *_ in data))
    print("selected positive direction",sum(crit>0 for *_,crit,zero in data))
    print("zero numerator at finite pole",sum(zero>0 for *_,zero in data))
    for a in range(1, 12):
        for d in range(1, 15):
            for f in (Poly([3]), 2*z-1):
                u = z/(3*a) if f.degree() == 0 else Poly([1])/(2*(a+d))
                assert a*f*u.derivative()+(a+d)*f.derivative()*u == 1
    print("constant or linear leading polynomials",11*14*2)


if __name__ == "__main__":
    main()
