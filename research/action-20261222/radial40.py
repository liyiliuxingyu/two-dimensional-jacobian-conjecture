"""G1270–1289. Pullbacks of exact forms and integral gaps."""
import sympy as s

z,t,u,e,h,i,j,r,d,a,b,c,x,y=s.symbols("z t u e h i j r d a b c x y")
f=s.Function('f')(z)
X=i/e*f-z*f.diff(z)
R=-f.diff(z)
assert s.simplify(X-z*R-i/e*f)==0
assert s.simplify(X.diff(z)-z*R.diff(z)+(i/e-1)*R)==0
print("one radial power and its two derivatives")
I,J,E,H=s.symbols("I J E H")
assert s.expand((1+I*E)*(1+J*H)-I*J*E*H)==1+I*E+J*H
U,V,p,D,A,B=s.symbols("U V p D A B")
eq1=p*d-r*A-J*U
eq2=(p-D)*d-r*(A-1)-J*V
assert s.expand(eq2-eq1-J*(U-V)+D*d-r)==0
print("top-degree determinant, consecutive horizontal degrees")
Y=s.Function('Y')(t,z)
g=1-z*f
T=t*g*Y
term=g*Y.diff(z)-z*f.diff(z)*Y+f*t*Y.diff(t)
assert s.simplify(g*T.diff(z)+f*t*T.diff(t)-t*g*term)==0
print("proportionality and change of parameter")
for n in range(2,13):
    w=s.symbols('w')
    # One cyclic packet with local parameter u, transversal u^n.
    disc=s.discriminant(w**n-t**(n+1),w)
    assert disc.as_powers_dict()[t]==n*n-1
    esc=s.discriminant(w**n-t**(n-1),w)
    assert esc.as_powers_dict()[t]==(n-1)**2
print("packet discriminants (finite cross-check) indices 2..12")
