"""The substitution at L, and the residue forced by exactness (G4075--4078)."""
from sympy import Poly, expand, symbols, diff, factorial


def check():
    X, b, w, c, d = symbols("X b w c d")
    P = (1+X)**3*(X-2)**2
    R = X**4+2*X
    for k in [4, 5, 6, 7]:
        f = -1+c*b+d*b**(k-1)+b**k*w
        for j in [6, k*3, k*3+1]:
            # Multiply first by b^j to keep polynomial exponents.
            poly = Poly(P.subs(X, f)+b*R.subs(X, f), w)
            lead = Poly(poly.nth(3), b)
            assert lead.nth(3*k) == diff(P, X, 3).subs(X, -1)/factorial(3)
            assert min(v[0] for v in lead.monoms()) == 3*k
            assert all(lead.nth(i) == 0 for i in range(3*k))
            assert (3*k-j < 0) == (j > k*3)
    print("k=4..7, order u=3, initial w^u coefficient = 9; order = ku-j")
    S, T, g1, g3, F0 = symbols("S T g1 g3 F0")
    Q = g3*b**2+w*b**3
    A = 2/b-g1-Q
    V = expand(F0+c*Q+d*Q**3+Q*A**2)
    assert V.subs(b, 0) == F0+4*g3
    assert expand(V.diff(b).subs(b, 0)-4*(w-g1*g3)) == 0
    height = -g3*S+(T-g1)*S**3+S**4
    for j in range(8):
        coeff = expand(height/S+height**(j+1)/(j+1)).coeff(S, 1)
        assert coeff == (-g3 if j == 0 else 0)
    print("V(0,w), V_b(0,w) and the first eight primitive residues: verified")


if __name__ == "__main__":
    check()
