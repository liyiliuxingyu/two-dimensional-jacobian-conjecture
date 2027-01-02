"""G6573--6581. Hermite interpolation, area and minimal relation."""
from sympy import symbols, Rational, binomial, diff, expand, Poly, cancel, QQ

a,b,r,t,k,z = symbols("A b r t k z")
def central(i):
    return Rational(binomial(2*i,i),4**i)

def R(n):
    return sum(central(i)*t**i for i in range(n))

def const(n):
    return (2*n-1)*central(n-1)

def B(n):
    return b*R(n).subs(t,1-b**2)

def C(n):
    return sum(const(n)*central(i)*t**i/(n+i) for i in range(n))

for n in range(1,28):
    f=Poly(R(n),t,domain=QQ)
    assert f-2*Poly(1-t,t)*f.diff()==Poly(const(n)*t**(n-1),t,domain=QQ)
    g=Poly(C(n),t,domain=QQ)
    assert 1-Poly(1-t,t)*f**2==Poly(t**n,t)*g
    assert g.degree()==n-1 and g.eval(0)!=0 and g.eval(1)==1
    assert g.gcd(g.diff()).degree()==0
print("truncated inverse root and square-free norm identities",27)

checks=0
for m in range(2,13):
    for i in range(m-1):
        zz=a*(1-b**2)
        h=zz**i
        mode=h*B(m-i)
        for sign in (-1,1):
            num=Poly(mode-sign*h,b)
            den=Poly((b-sign)**m,b)
            assert num.rem(den).is_zero
        wedge=diff(mode,b)*diff(zz,a)-diff(mode,a)*diff(zz,b)
        assert expand(wedge-(1-b**2)**m*const(m-i)*a**i)==0
        checks+=1
    # Identity in t=z/A, multiplied by A^N.
    u=C(m).subs(t,z/a)/a**m
    assert cancel(u*a**(2*m-1)-sum(const(m)*central(i)*z**i*a**(m-i-1)/(m+i)
                                   for i in range(m)))==0
print("signed congruences and area for basis terms",checks)
print("minimal relations",11)

for i in range(24):
    integral=sum(binomial(i,j)*z**(i-j)*r**(2*j+1)/(2*j+1) for j in range(i+1))
    assert expand(diff(integral,r)-(z+r**2)**i)==0
    leading=integral.subs({r:1,z:-1})
    assert leading*(-1)**i>0
    assert cancel(leading-(-1)**i/(const(i+1)))==0
print("odd primitives and exact leading coefficients",24)
print("Tests of local identities only. No existence claim.")
