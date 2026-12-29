"""Exact calculation for G3343--G3349. Bounds in the grid are not hypotheses."""
from fractions import Fraction
from math import gcd
from itertools import product
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

t, x = s.symbols("t x")
u, v, e, T, g, h = s.symbols("U V E T g h")
L, R, B = u-v, T-e, v+e
M = L+R
K = (-g*u, -g*v, h*e, h*T)
m = (v, -u, -T, e)

def cubic(k, a, center):
    return s.Poly(sum(ki*ai*s.prod(center+t*kj for j,kj in enumerate(k) if j != i)
                      for i,(ki,ai) in enumerate(zip(k,a))),t)

N = cubic(K,m,M)
assert s.expand(N.LC()+s.prod(K)*M) == 0 and N.degree() == 3
assert N.eval(0) == 0
assert s.expand(N.as_expr()+t*(g**2*u*v*L*(M+h*e*t)*(M+h*T*t)
                                  +h**2*e*T*R*(M-g*u*t)*(M-g*v*t))) == 0
print("Gradient polynomial: symbolic cubic and paired factors match.")
assert s.expand(M*(u*T-B**2) - ((u-B)*T*u + u*(T-B)*T) - B*(u-B)*(T-B)) == 0
print("Boundary subtraction: symbolic identity verified.")

def jet_test():
    # General plane-gradient equations, outside the two-triangle arithmetic.
    # Keep nilpotents. A count of three distinct solutions would be false.
    k, a, center = (-2,-1,1,2), (1,-4,-4,1), 6
    n = cubic(k,a,center)
    assert n.as_expr() == -24*t**3
    den = [center+q*t for q in k]
    z = [s.rem(ai*s.invert(di,t**3), t**3, domain=s.QQ) for ai,di in zip(a,den)]
    def mod(f):
        return s.rem(f,t**3,t,domain=s.QQ)
    assert mod(1+sum(z)) == 0
    assert mod(sum(ki*zi for ki,zi in zip(k,z))) == 0
    for zi,di,ai in zip(z,den,a):
        assert mod(di*zi-ai) == 0
    V = s.Matrix([[zi.coeff(t,j) for zi in z] for j in range(3)])
    assert V.rank() == 3
    assert s.expand(sum(k[i]*a[i] for i in range(4))) == 0
    print("Nonreduced example: one point, length 3, coordinate span",V.rank())

jet_test()
count = 0
for a in range(2,22):
    for b in range(1,a):
        f = (b*x**a-a*x**b)/(a-b)
        assert f.subs(x,1) == -1 and s.diff(f,x).subs(x,1) == 0
        assert s.diff(f,x,2).subs(x,1) == a*b
        count += 1
print("Double critical jets checked:",count)

def grid(bound):
    pairs = [(i,j) for i in range(2,bound+1) for j in range(1,i) if gcd(i,j)==1]
    same = eligible = integral = 0
    low = None
    for (U,V),(W,E) in product(pairs,repeat=2):
        l, r, b = U-V, W-E, V+E
        if l*l*W == r*r*U:
            assert (U,V)==(W,E)
            same += 1
        assert V+W+max(l-r,0) < U+W
        if min(U,W)<b:
            continue
        eligible += 1
        center = l+r
        totals = 0
        for exponent,c1,c2 in [(U,U-b,W),(W,U,W-b)]:
            branches = gcd(center,exponent)
            contact = center//branches
            if c1 % contact or c2 % contact:
                break
            assert (c1+c2)//contact==branches
            per_pair = (center//branches)*(exponent//branches)
            totals += (c1//contact)*(c2//contact)*per_pair
        else:
            integral += 1
            I = U*W-totals
            assert I==Fraction(U*W*b,center) and I>=b*b>=4
            low = min(low,I) if low is not None else I
    assert same == len(pairs) and low == 4
    print("Grid",bound,"pairs",len(pairs),"ordered",len(pairs)**2,
          "equal",same,"eligible",eligible,"integral",integral,"minimum",low)

grid(48)
print("All exact checks passed.")
