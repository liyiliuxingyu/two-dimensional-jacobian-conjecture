"""G111. Exact adjunction, coefficient and residue checks."""
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

z,v,b,c=s.symbols("z v b c")
g,h=s.Function("g")(z),s.Function("h")(z)
G=g+3*b/2
H=h+3*c/4
Y=v**3+g*v+h
X=v**4+(4*g/3+b)*v**2+(4*h/3+c)*v+2*g**2/9+2*b*g/3
J=X.diff(z)*Y.diff(v)-X.diff(v)*Y.diff(z)
assert s.expand(J+4*(G*H).diff(z)*v/3-4*g*G*g.diff(z)/9+4*H*h.diff(z)/3)==0
assert s.expand(X-4*v*Y/3+v**4/3-b*v**2-c*v-2*G**2/9+b**2/2)==0
pol=(v+z**2)**3-(z*(v+z**2)-1)**2
integral=s.integrate(pol,(v,0,-2/z))
assert s.cancel(integral+2*z**2-2/(3*z)-4/z**4)==0
assert s.residue(integral,z,0)==s.Rational(2,3)
Q=s.Rational
D2=16*Q(4,3)-Q(1,3)
KD=-8*Q(4,3)-Q(1,3)
assert (D2,KD,1+(D2+KD)/2)==(21,-11,6)
for r in (2,4):
    assert r+4*(4-r)==3*(5-r)+1
print("G111: (D^2,K.D,delta)",D2,KD,6,"Jacobian coefficients checked.")
print("G111b: integral",s.expand(integral))
