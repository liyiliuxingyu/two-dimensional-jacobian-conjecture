"""An exact symbolic check of G2810-15 and a joint permutation closure."""
from math import comb, gcd
from sympy import I, Rational, cancel, diff, discriminant, symbols, simplify, expand

x, s, b, c, z, u = symbols("x s b c z u")
R = z*(1+b*z+c*z**2)


def prim(j):
    return cancel(sum((-1)**i*comb(j,i)*(x**(2*i)-x)/(2*i-1)
                      for i in range(j+1))/(x-1)**(j+1))


def symbolic():
    J = expand(prim(1)+b*prim(2)*u+c*prim(3)*u**2)
    disc = discriminant(J, u)
    assert expand(discriminant(disc,x)-32*c*(5*b**2-18*c)/225) == 0
    self_eq = J.subs({x:-1,u:-2*s**2})
    assert expand(self_eq+1+Rational(4,3)*b*s**2+Rational(8,5)*c*s**4) == 0
    # Actual axis value by differentiating R three times in (2744).
    value = 0
    coeff = -1
    for j in range(1,4):
        coeff *= Rational(2, 2*j-1)
        value += s**(2*j-1)*coeff*diff(R,z,j).subs(z,0)
    assert expand(value-2*s*self_eq) == 0
    print("Discriminant and axis", value)
    f = R.subs({b:6,c:10})
    J0 = J.subs({b:6,c:10,u:(x-1)*s**2})
    verify = -1
    for e in I,-I:
        B = (-3+e)/10
        assert expand(f.subs(z,B)) == 0
        test = 3*diff(f,z,2)**2/(2*diff(f,z)*diff(f,z,3))
        assert simplify(test.subs(z,B)-(27+9*e)/10) == 0
        L = (1+e)*x+3+e
        D = (x-1)*L
        verify *= 1-D*s**2
        Z = -(x+1)/L
        assert simplify(Z.subs(x,1)-(-2+e)/5) == 0
        assert simplify(f.subs(z,Z).subs(x,1)) != 0
        r = (-1+e)/2
        Y = 2*(x+1)*(x-r)/(x+2-e)**3
        assert expand(diff(D,x).subs(x,r)) == 0
        assert simplify(1/D.subs(x,r)-(-7+e)/25) == 0
        assert expand(D.subs(x,-1)+4) == 0
        assert cancel(f.subs(z,Z)-x*Y,extension=I) == 0
        assert len({1,-2+e,-1,r}) == 4
    assert expand(verify-J0) == 0
    print("Both factors, signed roots, divisors and shared branch values verified")


def joint(a):
    # Start-indexed shifts. Each sign may change origins independently.
    gens = [((1,0,2,3),(1,0,0,0)), ((0,1,3,2),(0,0,1,0)),
            ((0,1,2,3),(1,0,1,0))]
    e = (tuple(range(4)), (0,)*4)
    H = {e}
    todo = [e]
    while todo:
        p, v = todo.pop()
        for q, w in gens:
            pair = tuple(q[j] for j in p), tuple((v[i]+w[j])%a for i,j in enumerate(p))
            if pair not in H:
                H.add(pair)
                todo.append(pair)
    assert all((sum(v)-p[0]-(p[2]-2)) % gcd(a,2) == 0 for p,v in H)
    P = {(p[:2],v[:2]) for p,v in H}
    assert len(P) == 2*a*a
    assert len(H) == 4*a**4 // gcd(a,2)
    print("Order",a,len(P),len(H))


if __name__ == "__main__":
    symbolic()
    for a in range(1,13):
        joint(a)
