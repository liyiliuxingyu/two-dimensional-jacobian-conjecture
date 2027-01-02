"""G5460--G5464. Trigonal third curves and coincidence polynomials."""
from sympy import Poly, Rational, cancel, expand, resultant, symbols
if not __debug__:
    raise RuntimeError("Enable assertions")

x,a,b,c,d,g,h,k,r,s,t,v,w = symbols("x a b c d g h k r s t v w")


def check(z):
    assert cancel(z) == 0, z


def pq(d, L, H):
    X = x-d
    return (Poly(a*L**2+X*L*H+a**2*H**2,x),
            Poly(X*L**3+6*a**2*L**2*H+3*a*X*L*H**2+(X**2-2*a**3)*H**3,x))


from sympy import discriminant, factor, gcd, rem, ZZ

P,Q = pq(3*b,x+b,1-a)
p1,q2,p0,q1 = P.nth(1),Q.nth(2)-Rational(9,8),P.nth(0)-Rational(3,64),Q.nth(1)
check(p1-2*b*(2*a-1))
check(-8*q2-(4*a-1)*(8*a*a-4*a-1)-48*b*b)
check(p0-a*a*(a-1)**2-(4*a-3)*b**2+Rational(3,64))
D4=w**3-(2*a+1)*w+4*b
for A,K,H,I,J in [(Rational(1,4),0,-Rational(3,256),Rational(27,2),-Rational(1,4)),
                  (Rational(1,2),Rational(1,48),-Rational(1,192),23,Rational(1,3))]:
    def test4(y):
        check(rem(expand(y.subs(a,A)),b*b-K,b) if K else y.subs({a:A,b:0}))
    for row in (p1,q2,p0-H,q1+8*b**3,discriminant(D4,w)-I,resultant(D4,w*w-4*a,w)-J):
        test4(row)
    print("E6 a =",A,"b^2 =",K,"contact = 4, disc, res =",I,J)

b = Rational(5)
d0 = (3*a*b+b**3+3*g)/2
c0 = -450-a**2-a*b**2+b*(3*a*b+b**3+g)/2
P,Q = pq(d0,b*x+c0,x+g)
for v in (P.nth(3)-5,P.nth(2)+450,Q.nth(4)):
    check(v)
q3,p1,q2,p0,q1 = Q.nth(3)+12150,P.nth(1)-12825,Q.nth(2)-850500,P.nth(0)+111375,Q.nth(1)+22416750
T=3*(a-3)*(a-5)
U=-11*a**3+45*a**2+195*a-715
B=(a-4)*(a*a-5*a-5)
E=3*a**4-41*a**3+195*a**2-375*a+245
Z=(27*a**7-34*a**6-6822*a**5+81195*a**4-410635*a**3+1053225*a**2-1331250*a+648800)
assert (U.subs(a,3),U.subs(a,5))==(-22,10)
check(p1-7*q3/3-5*(T*g-U)/6)
check(q3.subs(g,U/T)+15*B*E/T**2)
check(q2.subs(g,U/T)-5*B*Z/T**3)
assert discriminant(E,a)==2753325
assert Poly(E,a,modulus=2).is_irreducible
check(Poly(Z-a*a*(a+1)**2*(a**3+a+1),a,modulus=2).as_expr())
for h in (B,Z):
    assert gcd(E,h)==1
for z in (3,5):
    assert (B*E).subs(a,z)!=0
check(rem(U+(3*a+15)*T,a*a-5*a-5,a))
print("E8 first two differences, pivot, 7 roots and splitting verified")
sol={a:4,g:-27}
for v in (T*g-U,d0-52,c0+171,q3,p1,q2,p0+81,q1+3645):
    check(v.subs(sol))
xw=w**3-12*w+52
D5=5*xw-171-w*(xw-27)
assert discriminant(D5,w)==3572100
assert resultant(D5,w*w-16,w)==225
print("E8 a = 4, g = -27, contact = 5, disc, res = 3572100, 225")
print("Algebraic checks only. No assumption of a Keller realization.")
