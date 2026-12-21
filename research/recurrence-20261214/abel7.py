"""A51--59. Jets, double scaling and the fourth-power degree argument."""
from sympy import symbols, diff, cancel, expand, Poly, isprime, resultant

if not __debug__:
    raise RuntimeError("Do not disable assertions")


def jet():
    x, T, a, b, v, u, d, da, db, dv, du, dd = symbols(
        "x T a b v u d da db dv du dd")
    pairs = ((a, da), (b, db), (v, dv), (u, du), (d, dd))
    def dx(f):
        return diff(f,x) + sum(diff(f,t)*dt for t,dt in pairs)
    r = (T-b)/(2*x)
    P = x*r**2+b*r+a
    Q = x*r**3+v*r**2+u*r+d
    delta = b**2-4*x*a
    A = delta-x*dx(delta)
    D = 3*b**2-4*b*v+4*x*u
    G = Poly(cancel(32*x**4*(dx(P)*diff(Q,T)-diff(P,T)*dx(Q))),T)
    assert cancel(G.nth(0)-A*D) == 0
    assert cancel(G.nth(2)-3*A-3*D+2*x*dx(D)) == 0
    assert G.nth(4) == 1
    h, e, c, L, b2, u1 = symbols("h e c lam b2 u1")
    V = Poly(cancel(16*x**3*(x*r**4-h*r**3-e*r**2-c*r-L)),T)
    assert expand(V.nth(0)-(b**4+2*h*b**3-4*e*x*b**2+8*x**2*c*b-16*L*x**3)) == 0
    assert expand(V.nth(2)-6*b**2-6*h*b+4*x*e) == 0
    assert expand(V.nth(1)+4*b**3+6*h*b**2-8*x*e*b+8*x**2*c) == 0
    D2 = expand(D.subs({b:-h+b2*x*x,v:-h+5*b2*x*x/2,u:-e+u1*x})).coeff(x,2)
    assert expand(D2-4*(u1+2*h*b2)) == 0
    assert expand(h*(2*(u1-h*b2)/3-u1)+h*D2/12) == 0
    print("A51--52: generic Jacobian coefficients and initial identities verified.")


def scaling():
    s,z,X,h,e,c,l,b,D,A = symbols("s z X h e c lam b D A")
    def L(x,b,h,e,c,l):
        return b**4+2*h*b**3-4*e*x*b*b+8*c*x*x*b-16*l*x**3
    assert cancel(L(X,b/z,h/z,s*e/z**2,s**2*c/z**3,s**3*l/z**4)
                  - L(s*X,b,h,e,c,l)/z**4)==0
    E = cancel(L(X,z*b,z*h,e,z**3*c,z**2*l)/z**2)
    assert expand(E.subs(z,0)+4*e*X*b*b+16*l*X**3)==0
    C, Cp, Ap, N, M = symbols("C Cp Ap N M")
    V = C**4-M*A
    dV = 4*C**3*Cp-M*Ap-N*M*A/X
    W = 4*X*A*Cp-(N*A+X*Ap)*C
    assert cancel(C**3*W-X*A*dV+(N*A+X*Ap)*V)==0
    print("A53, A56, A58: scaling, first nonzero layer and derivative identity verified.")


def bounds():
    count = pairs = 0
    for l in range(3,501):
        p = 4*l-3
        if not isprime(p):
            continue
        count += 1
        assert all((2*k-3)%p and (2*(2*l+k)-6)%p for k in range(2*l))
        for s in range((l+1)//2,l):
            a = 4*s-2*l
            assert 4*s<p and a<2*s
            assert (2*s-2*l)%p
            if a>0:
                assert a>=2 and 2*a-s==7*s-4*l
            pairs += 1
    print("A54--59: primes and possible degree pairs through l=500:",count,pairs)


if __name__=="__main__":
    jet()
    scaling()
    bounds()
