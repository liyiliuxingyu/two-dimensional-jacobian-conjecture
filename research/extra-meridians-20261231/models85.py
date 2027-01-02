"""Check each parametrization and compute the critical algebra without using it."""
from sympy import (Matrix, Poly, QQ, Rational, diff, expand, eye, groebner, hessian,
                   resultant, sqrt, symbols)

if not __debug__:
    raise RuntimeError("Enable assertions")
x,y,u,T,Z = symbols("x y u T Z")


def form(m):
    if m == 4:
        P = x**2+Rational(3,64)
        Q = x**4+9*x**2/8
        value = 3*sqrt(3)/256
    else:
        P = 5*x**3-450*x**2+12825*x-111375
        Q = x**5-12150*x**3+850500*x**2-22416750*x+Rational(422364375,2)
        value = 18225*sqrt(5)/2
    return y**3-3*P*y-Q, value


def parameter(m, sign):
    if m == 4:
        e = sign*sqrt(3)
        return u**3-3*(1+e)*u/4, u**4-e*u**2-e/4
    e = sign*sqrt(5)
    a,d,g = (5+3*e)/2, (95+9*e)/2, -(45+9*e)/2
    xx = u**3-3*a*u+d
    return xx, expand((5*xx-180)*u+(xx+g)*(u**2-2*a))


def critical(F, m, value):
    fx,fy = diff(F,x),diff(F,y)
    N = 2*(m-1)
    # The shear separates the critical points, including the two over x=0 for E6.
    pol = Poly(resultant(fx.subs(x,Z-y),fy.subs(x,Z-y),y), Z,domain=QQ)
    assert pol.degree() == N and pol.gcd(pol.diff()).degree() == 0
    G = groebner([fx,fy],y,x,order="grevlex",domain=QQ)
    assert G.is_zero_dimensional
    lm = [p.LM(order=G.order).exponents for p in G.polys]
    a = min(i for i,j in lm if j==0)
    b = min(j for i,j in lm if i==0)
    basis = [y**i*x**j for i in range(a) for j in range(b)
             if all(i < l or j < r for l,r in lm)]
    assert len(basis)==N
    def mul(f):
        cols = []
        for z in basis:
            rem = Poly(G.reduce(expand(z*f))[1],y,x,domain=QQ)
            col = [rem.coeff_monomial(B) for B in basis]
            assert expand(rem.as_expr()-sum(B*h for B,h in zip(basis,col)))==0
            cols.append(col)
        return Matrix(cols).T
    V = mul(F)
    h = mul(hessian(F,(x,y)).det()).det()
    assert h != 0
    assert V*V == value**2*eye(N)
    assert expand(V.charpoly(T).as_expr()-(T**2-value**2)**(m-1))==0
    print("m",m,"simple critical points",N,"basis",basis)
    print("Hessian norm",h,"critical values squared",value**2,"each",m-1)


for m in (4,5):
    F,value = form(m)
    critical(F,m,value)
    for sign in (1,-1):
        xx,yy = parameter(m,sign)
        assert expand(F.subs({x:xx,y:yy})+sign*value)==0
        P = Poly(xx,u,extension=True)
        Q = Poly(yy,u,extension=True)
        assert P.degree()==3 and Q.degree()==m
        assert P.diff().gcd(Q.diff()).degree()==0
    print("both parametrizations exact and immersive")
