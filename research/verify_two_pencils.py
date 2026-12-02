"""Exact checks for the two transverse pencils, using SymPy."""
import sympy as s

a,c,w,d,X,h,z = s.symbols("a c w d X h z")
p = w*(X+(a-c)*w)**3-d*X**3
assert s.expand(s.discriminant(p,X)+27*d**2*w**8*(a-c)**6)==0
assert s.factor(p.subs(X,-a*w)-w**3*(a**3*d-c**3*w))==0
assert s.Poly(p,X).LC()==w-d
for aa,cc,ww,dd in [(1,2,1,3),(2,1,3,1),(1,2,1,1),(1,2,1,8)]:
    poly=s.Poly(p.subs({X:h**4,a:aa,c:cc,w:ww,d:dd}),h)
    punctures=s.Poly(h**4+aa*ww,h)
    assert poly.degree()==(8 if ww==dd else 12)
    assert poly.gcd(poly.diff()).degree()==0
    assert poly.gcd(punctures).degree()==(4 if aa**3*dd==cc**3*ww else 0)
L,H=z**6+z**2,z**9+z**5
assert s.expand((L**3-H**2)**3-L**4*H**2)==0
print("Verified discriminant, boundary resultant evaluation, both slice directions and both degenerations.")
