"""Exact identities for the two plane charts and the order-one residue."""
from sympy import Matrix, Poly, cancel, diff, expand, symbols


def double_chart():
    p, t, b, z = symbols("p t b z")
    pp = 1/p
    tt = p**3*t+b*(p-p**2)
    assert cancel(pp**3*tt+b*(pp-pp**2)-t) == 0
    assert Matrix([pp, tt]).jacobian([p, t]).det() == -p
    assert cancel((pp-1)*(-p)-(p-1)) == 0
    assert cancel(tt.subs({p: -1, t: -b})+b) == 0
    print("P'=1/P, Q'=P^3 Q+b(P-P^2): square=id, J=-P, fixed F=P-1")
    for h in range(1, 9):
        coeff = symbols("a0:"+str(h+1))
        q = b*z-b*z**2+t*z**3
        B = sum(coeff[i]*q**i for i in range(h+1))
        prim = sum(coeff[i]*q**(i+1)/(i+1) for i in range(h+1))
        res = expand(q/z+prim).coeff(z, 1)
        assert res == coeff[0]*b-b
        zx = 1+z*expand(B).coeff(z, 0)+z**2*expand(B).coeff(z, 1)
        # Terms of z*x above order two cannot reach order three below.
        scaled = expand(zx**3*q-b*z*zx**2)
        assert scaled.coeff(z, 1) == 0
        y0 = scaled.coeff(z, 2)
        assert expand(y0.subs(coeff[0], 1)) == 0
        y1 = scaled.coeff(z, 3)
        assert diff(y1, t) == 1
    print("1<=h<=8: residue=b*(B(0)-1), affine parameter slope=1 after B(0)=1")
    for h in range(1, 35):
        f = Poly(1+p**(3*h+1), p)
        assert f.gcd(f.diff()).degree() == 0
        for d in range(1, 35):
            assert all(h*(2*d+j)+j < (3*h+1)*d for j in range(d))
    print("1<=h,d<=34: no multiple leading roots, all lower terms have strict gap")


if __name__ == "__main__":
    double_chart()
