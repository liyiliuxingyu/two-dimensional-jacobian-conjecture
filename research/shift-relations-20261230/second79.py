"""Second-order expansion at infinity for the correction column."""
from sympy import Poly, symbols, diff, Rational as F, expand
p,a,b,x,u = symbols("p a b x u")

def cut(A):
    return expand(A).as_poly(x).rem(Poly(x**3,x)).as_expr()

def jet(m):
    z=p*m
    y=1+m*a*x+(m*b+m*(m-1)*a*a/2)*x*x
    # d/du (u^z sum c_i u^-i) = u^z x sum (z-i) c_i x^i.
    def der(A):return cut(x*z*A-x*x*diff(A,x))
    H=cut(y-der(y)/m+der(der(y))/(m*m))
    expect=cut(y*(1-p*x+(a+p*p-p/m)*x*x))
    assert expand(H-expect)==0 and expand(cut(H+der(H)/m)-y)==0
    return H
D=cut(jet(3)**2-jet(2)*jet(4))
assert expand(D-p*x**2/12)==0
print("K3^2-K2 K4 after removing u^(6p), modulo x^3:",D)
print("scaled difference of columns:",expand(-F(32,9)*D))

def inverse(P,m):
    A=P**m
    # Repeated substitution in m K + K' = m P^m from top degree down.
    V=Poly(0,u,domain="QQ")
    for j in range(m*P.degree(),-1,-1):
        c=A.nth(j)-(j+1)*V.nth(j+1)/F(m)
        V+=Poly(c*u**j,u,domain="QQ")
    assert V.mul_ground(m)+V.diff()==A.mul_ground(m)
    return V
cases=0
for n in range(1,10):
    for B in [u**n, (u-1)**n, u**n+3*u**(n-1)-2, u**n+u**(n//2)+1, (u+1)*(u-3)**(n-1)]:
        H=Poly(B,u,domain="QQ")
        K2,K3,K4=(inverse(H,m) for m in [2,3,4])
        C=K3**2-K2*K4
        assert C.degree()==6*n-2 and C.LC()==H.LC()**6*F(n,12)
        cases+=1
print("exact polynomial examples",cases)
