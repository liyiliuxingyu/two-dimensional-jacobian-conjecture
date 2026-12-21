"""G99-G102. Exact coefficient checks independent of the geometry."""
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

z,rho,v,t,b,a,c,h=s.symbols("z rho v t b a c h")
xi,P,k,A,B=s.symbols("xi P k A B")
U=z**2*B/(2*k)
C=(U**2-P)/z
R=(P+U**2)/z**2-A/k
X=z*rho**2-2*U*rho+C  # bX of (99b)
assert s.cancel(X.subs(rho,(xi+U)/z)-(xi**2-P)/z)==0
assert s.cancel((k*(rho**2-R)-A-k*X/z-B*(z*rho-U)))==0
U,C,R=(s.Function(f)(z) for f in ("U","C","R"))
X=z*rho**2-2*U*rho+C
Y=rho**2-R
J=rho**3-2*U.diff(z)*rho**2+(C.diff(z)+z*R.diff(z))*rho-U*R.diff(z)
assert s.expand(X.diff(z)*Y.diff(rho)-X.diff(rho)*Y.diff(z)-2*J)==0
print("G99 square completion and Jacobian checked.")

curve=v**3-(z*v-1)**2
assert s.cancel(curve.subs({z:t**2+1/t,v:t**-2}))==0
assert s.factor(s.discriminant(curve,v))==4*z**3-27
B=b*z**2+a*z+c
poly=s.Poly(s.expand(curve.subs(v,rho-B)),rho)
assert poly.all_coeffs()==[1,s.expand(-3*B-z**2),
                          s.expand(3*B**2+2*z**2*B+2*z),
                          s.expand(-B**3-(z*B+1)**2)]
print("G101 Laurent parametrization and cubic discriminant checked.")

# Use only the polynomial part of the square, keeping c free.
U=s.integrate((3*B+z**2)/2,z)+h
R=(z**2+B)**2-4*((b+1)*z+a)
assert s.cancel(R-((B+z**2-2/z)**2+4*c/z-4/z**2))==0
F=s.Poly(6*(U*R.diff(z)-B**3-(z*B+1)**2),z)
f=3*b**2+8*b+2
assert s.expand(F.nth(6)-2*(b+1)*f)==0
for i in [6,5,4,3,0]:
    print("coefficient",i,s.factor(F.nth(i)))
# Since b+1 is nonzero, f=0 is necessary. Check elimination over Q.
assert s.groebner(F.all_coeffs()+[f],a,b,c,h,domain=s.QQ).polys[0].as_expr()==1
assert s.gcd(f,(b+2)*(3*b+2))==1
assert s.gcd(f,30*b**2+76*b+40)==1
g=F.nth(3).subs({a:0,c:0,h:-1/(4*(b+1))})
assert s.cancel(g+4*f+2*(b+1))==0
print("G102 coefficient obstruction: unit ideal over Q.")
