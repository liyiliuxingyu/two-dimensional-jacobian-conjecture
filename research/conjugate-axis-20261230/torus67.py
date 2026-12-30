"""Local checks of the torus computation. No geometry inferred from a search."""
from sympy import Matrix, Poly, cancel, expand, symbols
from math import gcd


def exponents():
    count = 0
    survivors = []
    for A in range(2, 251):
        for B in range(1, A):
            c, rem = divmod(A*A-1, B)
            if rem:
                continue
            M = Matrix([[-A, -B], [c, A]])
            assert M*M == Matrix.eye(2) and M.det() == -1
            e = Matrix([[c, A-1]])
            assert e*M == -e
            g = gcd(c, A-1)
            assert gcd(c//g, (A-1)//g) == 1
            for m in range(1, min(c//A, (A-1)//B)+1):
                count += 1
                assert c > m*A
                if A-1 == m*B and A-1 <= 1:
                    survivors.append((A, B, c, m))
    assert survivors == [(2, 1, 3, 1)]
    print("2<=A<=250, positive B,c,m with Bc=A^2-1, c>=mA, A-1>=mB:", count)
    print("after ordinary second line and simple zero at meeting:", survivors)


def formulas():
    S, T, C, alpha, delta = symbols("S T C alpha delta", nonzero=True)
    a, b = 1/S, S+C*S**3*T
    ap, bp = 1/T, T+C*T**3*S
    v, vp = expand(a*b-1), expand(ap*bp-1)
    assert cancel(C*a**(-2)/v-ap) == cancel(a**3*v**2/C-vp) == 0
    J = Matrix([a, b]).jacobian([S, T]).det()
    Jp = Matrix([ap, bp]).jacobian([S, T]).det()
    assert J == -C*S and Jp == C*T and cancel(Jp/J+vp/v) == 0
    L = expand((b-alpha*a-delta)*S)
    Lp = expand((bp-alpha*ap-delta)*T)
    D = Poly(L+Lp, S, T)
    assert D.total_degree() == 5 and D.nth(0, 0) == -2*alpha
    assert cancel((Lp-L).subs(T, S)) == 0
    assert cancel((Lp+L).subs(T, S).coeff(C)-2*S**5) == 0
    print("two chart inversions, determinant and degree 5 bracket verified")
    print("L+L' =", D.as_expr())
    for bound in (3, 4):
        pairs = [(i, j) for i in range(bound+1) for j in range(bound+1-i)]
        # All monomials with j>0 and 2j-i<0 at a=0.
        extra = [(i, j) for i, j in pairs if j and i > 2*j]
        assert extra == ([] if bound == 3 else [(3, 1)])
        print("total degree <=", bound, "extra poles:", extra)


if __name__ == "__main__":
    exponents()
    formulas()
