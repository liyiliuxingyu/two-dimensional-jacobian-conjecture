"""G2792-2806. Rational-polynomial tests and exhaustive integer identities."""
from math import comb, gcd
from functools import lru_cache
from sympy import QQ, Poly, Rational, symbols

x, y = symbols("x y")
X = Poly(x, x, domain=QQ)
one = X**0


@lru_cache(None)
def primitive(p, q, j):
    cs = [Rational((-1)**i*comb(j, i), q*i-p) for i in range(j+1)]
    C = sum(cs)
    R = sum(c*(X**(q*i)-X**p) for i, c in enumerate(cs))
    P = R.exquo((X-1)**(j+1))
    assert X*R.diff()-p*R == (1-X**q)**j
    assert C != 0 and P.degree() == (q-1)*j-1
    assert P.gcd(X*(1-X**q)*P.diff()) == one
    return C, R, P


def check_polys(p, q, l, k):
    m, h = p*l, p*k
    M, r = m+h, Rational(p, q)
    D, nu = q*M-m-1, (q-1)*M-p-1
    assert h >= 1 and nu >= 0
    dat = [primitive(p,q,m+i) for i in range(h+1)]
    for i in range(h):
        C, R, P = dat[i]
        E, T, W = dat[i+1]
        j = m+i+1
        assert (j-r)*E == j*C
        assert (q*j-p)*T == q*j*R+(1-X**q)**j
        assert P.gcd(W) == one
    A = sum((-1)**i*comb(h,i)*dat[i][0]*X**i for i in range(h+1))
    assert A.degree() == h and A.gcd(A.diff()) == one
    assert A.eval(0)*A.eval(1) != 0
    assert X*(1-X)*A.diff().diff()+((m+1-r)-(m+2-h)*X)*A.diff()+h*(m+1)*A == 0
    # H defined first from the two critical values.
    H = sum((-1)**i*comb(h,i)*dat[i][1]*(1-X**q)**(h-i)
            for i in range(h+1)).exquo(X**p)
    # Independently expand both factors before integrating.
    J = sum(Rational((-1)**(j+h-i)*comb(m, j)*comb(h, i),
                     q*(i+j)-p)*(X**(q*(h+j)-p)-X**(q*(h-i)))
            for j in range(m+1) for i in range(h+1))
    assert H == J and H.degree() == q*M-p
    ordinary = H.exquo((X-1)**(M+1))
    assert ordinary.degree() == nu
    assert ordinary.gcd(X*(X**q-1)*ordinary.diff()) == one
    # Pullback of the second order equation for L under y=1-x^q.
    # L up to a constant is H/Y^(M+1).
    Y, n = 1-X**q, M+1
    d, dd = Y.diff(), Y.diff().diff()
    W = H.diff()*Y-n*H*d
    U = (W.diff()*Y-(n+1)*W*d)*d-W*Y*dd
    assert (1-Y)*U+(M+2-(m+3+r)*Y)*W*d**2-(1+r)*(m+1)*H*Y*d**3 == 0
    # At the two non-ordinary charts test the tangent polynomials.
    K = sum(Rational(comb(h,i), m+h-i+1)*X**i for i in range(h+1))
    T = sum(Rational(comb(h,i), q*(m+i)-p)*X**i for i in range(h+1))
    for B in K,T:
        assert B.degree() == h and B.gcd(B.diff()) == one
        assert B.eval(-1)*B.eval(0) != 0
    assert (M+1)*K-X*K.diff() == (X+1)**h
    assert (q*m-p)*T+q*X*T.diff() == (1+X)**h
    if 1 <= nu <= 48:
        # lambda=1/(1-x^q) on the ordinary roots, eliminate x.
        W = Poly(ordinary.as_expr(),x,y).resultant(Poly(y*(1-x**q)-1,x,y))
        assert W.degree() == nu and W.gcd(W.diff()).degree() == 0
        assert W.gcd(Poly(A.as_expr().subs(x,y), y)).degree() == 0
        assert W.eval(0)*W.eval(1) != 0
        return 1
    return 0


def integers(p,q,l,k):
    m, h = p*l, p*k
    M, D = m+h, q*(m+h)-m-1
    delta, nu = (q-1)*m-1, (q-1)*M-p-1
    b, c = q*(l+k)-1, q*l-1
    base = -2*D+h*((q-1)*(m+1)+nu)
    assert base+2 == 2*(D-1)*(h-1)-(q+1)*h*(h-1)-k*p*(p-1)
    C = -2*D+q*h*((q-1)*m+nu)
    assert C == q*base+(D+delta)*(q-1)
    assert min(base,C) >= -2 and not (base%2 or C%2)
    rows = [(h,1),(D-h,-b),(delta,c),(q*h*(q-1),l),(q*nu,k)]
    assert sum(u*j for u,j in rows) == 0
    for a in range(1, 33):
        root = a*C+sum(u*(a-gcd(a,j)) for u,j in rows)
        # Compute by the projection to s rather than to C.
        inf = h+(D-h)*gcd(a,b)
        zero = delta*gcd(a,c)+q*h*a
        self_points = (q-1)*gcd(a,l)+(D-(q-1)*(m+1))*a
        other_points = gcd(a,k)+(D-h-1)*a
        assert root == -inf-zero+q*h*(a*D-self_points)+q*nu*(a*D-other_points)
        assert root >= -2 and root%2 == 0


if __name__ == "__main__":
    count = elim = numerical = 0
    for p in range(1,13):
        for q in range(2,15):
            if gcd(p,q) != 1:
                continue
            for l in range(1,11):
                for k in range(1,11):
                    integers(p,q,l,k)
                    numerical += 1
                    if p <= 4 and q <= 5 and l+k <= 6 and q*p*(l+k) <= 70:
                        elim += check_polys(p,q,l,k)
                        count += 1
    print("Polynomial, primitive, ODE and boundary checks", count)
    print("Intersection-value resultants", elim)
    print("Integer genus and divisor checks", numerical)
    print("Full projection checks", 32*numerical)
