"""Symbolic check of the conditional, untranslated first forced layer."""
import sympy as S
u,x,h,k,g=S.symbols("u x h k g")
r=(u**2-3)/3
p,q=3*r+1,2*r+1
v=u*(u+1)/(2*(2*u**2-3))
t=p/q
a2,a3=map(S.factor,(t*(v+(t-1)/2),t*(t-1)*(v+(t-2)/6)))
a,b=1+t*x+a2*x**2+a3*x**3,1+x+v*x**2
c,d=h+k*x+a3*x**2,g+v*x
f=S.Poly(q*b*c.diff(x)-(p-r-1)*c*b.diff(x)+(q-r-1)*a.diff(x)*d-p*a*d.diff(x)-a3*v*x**3,x)
assert f.degree()==2
mat,y=S.linear_eq_to_matrix(f.all_coeffs(),h,k,g)
assert S.factor(mat.det()+u**2*(u+2)*(u**2-3)**3*(u**2-2)/(3*(2*u**2-3)**3))==0
C0,C1,D0=map(S.factor,mat.inv()*y)
print("solution",C0,C1,D0)
assert all(S.cancel(v.subs({h:C0,k:C1,g:D0}))==0 for v in f.all_coeffs())
C,D=c.subs({h:C0,k:C1}),d.subs({g:D0})
F=S.factor((C-a.diff(x))*b**2-C0*a**2)
G=S.factor((D-b.diff(x))*b-D0*a)
F,G=S.fraction(F)[0],S.fraction(G)[0]
H=375*u**7+2666*u**6+5901*u**5+570*u**4-13680*u**3-11880*u**2+6804*u+8748
assert S.Poly(H,u).is_irreducible
R=-62208*u**9*(u+1)**4*(u+2)**5*(u+3)*(2*u+3)**4
R*=(u**2-3)**3*(u**2-2)**3*(2*u**2-3)**18*H
assert S.expand(S.resultant(F,G,x)-R)==0
print("resultant",R)
h0=S.gcd(S.Poly(F.subs(u,-3),x),S.Poly(G.subs(u,-3),x)).monic().as_expr()
print("u=-3 residual gcd",h0)
assert h0==x+5
assert a.subs({x:-5,u:-3})==b.subs({x:-5,u:-3})==1
print("The extra factor has degree 7 and is irreducible over Q.")
