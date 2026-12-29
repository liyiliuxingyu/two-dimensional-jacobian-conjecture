"""G2282-89. Exact node data and the formal models of G2172; no global completion."""
from fractions import Fraction as Q
from math import gcd
from sympy import symbols, cancel, Rational, diff, integrate, Poly, expand, Matrix

if not __debug__:
    raise RuntimeError("Enable assertions")

z, x, y, c = symbols("z x y c")
tests = 0
for b in range(2, 9):
    for m in range(1, 8):
        for n in range(1, 5):
            if gcd(n, m) > 1:
                continue
            # G2172: phi=D*m, d=D*(b-1), take D=n. B=z^m(z^b-1)^n.
            h, d = m*n, (b-1)*n
            ell, k = h//gcd(h, d), d//gcd(h, d)
            L = z**m*(z**b-1)**n
            a = Rational(b*(m+(b-1)*n), m)
            F = (z**b-1)*z**(1-b)/a
            assert cancel(diff(F, z)+Rational(d,h)*diff(L, z)/L*F-1) == 0
            # Factor exponents by cancellation, then test the derivative
            # on a polynomial with no latent denominators.
            T = ell + n*k
            assert k*m == (b-1)*ell
            assert T*b == a*ell
            assert b*T == ell+k*(m+n*b)
            if m <= 3 and n <= 2 and b <= 5:
                C = cancel((a*F)**ell*L**k)
                assert expand(C-(z**b-1)**T) == 0
                assert cancel(diff(C,z)-ell*a**ell*L**k*F**(ell-1)) == 0
            # Actual limits: at each root of z^b=1 get zero;
            # at the central direction L_old^m=(-1)^n * T_old.
            assert (-1)**T == (-1)**ell * (-1)**(n*k)
            D = Q(d,h)
            # Nonzero and matched: b roots of a binomial each with T
            # inverse values, minus one whole b-fold central point.
            new = (h//ell)*(b*T-b)
            slope = h+d*(m+b*n)-(h+d*m)//ell
            assert new == slope
            assert h+d*(m+b*n) == b*(h+d*n)  # zero is filled
            tests += 1
print("G2172 -> G2283-85 exact cyclic germs", tests)

labels = 0
for phi in range(1, 61):
    for nu in range(1, phi+1):
        if phi % nu:
            continue
        h = phi//nu
        for d in range(1, 39):
            ell = h//gcd(h,d)
            for j in range(nu):
                orbit = [(k*d) % phi for k in range(j, phi, nu)]
                assert len(set(orbit)) == ell
                assert all(orbit.count(v) == h//ell for v in set(orbit))
                assert len({(v*ell) % phi for v in orbit}) == 1
                labels += 1
print("G2284 conditional phase orbits", labels)

polys = 0
for s in range(2, 8):
    for u in range(1, 7):
        H = integrate((z**s-1)**u, z)
        assert diff(H,z).expand() == expand((z**s-1)**u)
        assert H.subs(z,1) != 0
        # Includes all primitive and nonprimitive s-th roots at once.
        assert Poly(H-H.subs(z,1)*z,z).rem(Poly(z**s-1,z)).is_zero
        polys += 1
print("G2295 distinct critical values", polys)

# Test the normalized critical-value map of G2289 at rational configurations.
for u, v in [(1,1),(1,2),(3,1),(2,3),(4,4)]:
    H = integrate((z-x)**u*(z-y)**v, z)+c
    J = Matrix([u*x+v*y,H.subs(z,x),H.subs(z,y)]).jacobian([x,y,c])
    for m in (1,3,5):
        assert J.subs({x: m*v,y: -m*u,c: 0}).det() != 0
print("G2289 nonsingular critical value matrices", 15)
