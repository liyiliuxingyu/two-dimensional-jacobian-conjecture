"""Rational tests for the differential and the zero-residue condition."""
from sympy import I, Poly, cancel, diff, fraction, limit, oo, residue, symbols

u, z = symbols("u z")
x = (u-1)**2/u
t = (u**2+u+2)/(u**2-1)
H = 1/(u-I)
y = cancel(diff(H, u)/diff(x, u))
assert cancel(y*diff(x, u)-diff(H, u)) == 0
assert cancel(x.subs(u, 1/u)-x) == 0
assert cancel(y.subs(u, 1/u)-y) != 0

def order(f, a):
    g = cancel(f.subs(u, 1/z if a == oo else a+z))
    top, bot = fraction(g)
    return min(i for i, in Poly(top,z).monoms())-min(i for i, in Poly(bot,z).monoms())

def degree(f):
    return max(Poly(p,u).degree() for p in fraction(cancel(f)))

assert [degree(f) for f in (x,y,t,H)] == [2,4,2,1]
for a in (1,-1,I):
    c = x.subs(u,a)
    data = (order(x-c,a),-order(y,a),-order(t,a),order(y*diff(x,u),a))
    assert data == ((2,1,1,0) if a != I else (1,2,0,-2))
    assert cancel(residue(cancel(y*diff(x,u)), u,a))==0
    print("u",a,"(ord(x-c), pole y, pole t, ord(y dx))",data)
for a in (0,oo):
    assert order(x,a)==-1 and order(y,a)==2
    assert limit(cancel(x**2*y),u,a)==-1
    assert order(y+1/x**2,a)==3
    print("u",a,"third coefficient",limit(cancel(x**3*(y+1/x**2)),u,a))
for a in range(1,8):
    for s in range(1,8):
        f = z**(-s)*diff(z**a,z)
        assert residue(f,z,0)==(a if a==s else 0)
# Local residue tests alone do not imply the polynomial map exists.
print("49 leading monomials. This is a differential model only.")
