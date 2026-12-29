"""Checks for G3289--3308. No test assumes existence of a noninvertible Keller map."""
from itertools import product
from fractions import Fraction
import sympy as s

assert __debug__
t, x, y, a, b, c, d, da, db, dc, dd = s.symbols("t x y a b c d da db dc dd")
L, M, H = x+c, y+b, b*c-a
F = a+b*x+c*y+x*y
J, dH = da+x*db+y*dc, db*c+b*dc-da
T = dc*M-db*L
E = dH**2-4*db*dc*H


def exact(f):
    assert s.cancel(f) == 0, f


exact(L*M-H-F)
exact(J+dH-db*L-dc*M)
exact(T**2-J**2-2*dH*J-E+4*db*dc*F)
exact((-db*L+dc*M)-T)
exact(J*L-(db*L**2-dH*L+dc*H)-dc*F)
exact((da+x*db)*(1+x*d)-(a+x*b)*x*dd
      - (db*d-b*dd)*x**2-(db+da*d-a*dd)*x-da)
s0 = t**2*(1+x)+y*(t+x)
assert s0.subs({t:0,y:0}) == s.diff(s0,t).subs({t:0,y:0}) == 0
assert s.diff(s0,t,2).subs({t:0,y:0}) != 0
print("G3290, G3294, G3299: axis example and polynomial identities checked")

i, j, k, z, xi, eta, la, mu, e = s.symbols("i j k z xi eta la mu e")
n = i+j
R, S = -(k-j)/(i-j), (k-i)/(i-j)
exact(R+S+1)
exact(i*R+j*S+k)
exact(i*(k-i)-j*(k-j)-(i-j)*(k-n))
exact((k-i)*(k-j)-i*j-k*(k-n))
exact((n*t-i*eta-j*xi)**2-n**2*(t-xi)*(t-eta)
      - n*(i-j)*(xi-eta)*t-(i*eta+j*xi)**2+n**2*xi*eta)
exact(2*n*(n-e)*la*mu-n**2*la*mu-n*(n-2*e)*la*mu)
print("G3296--3297, G3301--3302: secondary poles and leading cancellations checked")

# Avoid substituting the formula for the expected leading coefficient into
# the actual discriminant. Build the polynomials, differentiate and compare.
def disc(b, c, H):
    return s.Poly(s.diff(H,t)**2-4*s.diff(b,t)*s.diff(c,t)*H,t)

same = distinct = equal = 0
for i in range(2,11):
    for j in range(1,i+1):
        N = i+j
        b, c = 2*t**i, 3*(t-2)**j
        top = s.Rational(4*i*j,N**2)
        if i == j:
            for f in [-2,2,3]:
                assert disc(b,c,f*b*c).degree() == 2*N-2
                equal += 1
            continue
        assert disc(b,c,top*b*c).degree() == 2*N-3
        distinct += 1
        c = 3*t**j
        assert disc(b,c,top*b*c).is_zero
        for w in range(1,j+1):
            for lower in [0,5]:
                h = -3*t**(N-w)+(lower*t**i if w<j else 0)
                for g in (h, top*b*c+h):
                    assert disc(b,c,g).degree() == 2*N-2-w
                    same += 1
print("G3301, G3302, G3306: direct polynomial tests",same,distinct,equal)

# A family with identically zero discriminant is not empty as polynomial data.
b, c = t**2, t
H = s.Rational(8,9)*t**3
a = b*c-H
u, v = -t/3, t**2/3
assert disc(b,c,H).is_zero
f = a+b*x+c*y+x*y
exact(f.subs({x:u,y:v}))
exact(s.diff(f,t).subs({x:u,y:v}))
print("G3300b: zero discriminant with a nonconstant critical pair checked")

# Independent finite check of the last numerical sieve. Twice the
# candidate degree h is kept integral. Eliminate the upper bound on p+q
# using s <= N*r-p-q. Count only degrees; this is not a geometric test.
tested = surviving = 0
for i,j,r in product(range(2,16),range(1,16),range(1,26)):
    if j>=i:
        continue
    N = i+j
    for degJ in range(0,(N-2)*r):
        for mode in (0,1):
            if mode and j>1:
                continue
            twice_h = ((N-1)*r+degJ if mode else (2*N-3)*r)
            tested += 1
            if twice_h%2:
                continue
            lo = twice_h//2+(N-1)*r-2*degJ+2
            hi = N*r-degJ
            if lo>hi:
                continue
            assert 2*lo>=3*r+4
            if j>1:
                assert degJ>(i-1)*r
            surviving += 1
assert surviving
for a,b in product(range(1,101),repeat=2):
    assert (Fraction(1,a)+Fraction(1,b)>Fraction(3,2)) == (a==b==1)
print("G3302--3303: tested degree profiles",tested,"passing relaxed bounds",surviving)
