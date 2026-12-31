"""Eliminate all remaining coefficients for q=2, m=5, h=1."""
import sympy as s
a,b,y,z=s.symbols("a b y z")
p=a*z+b
v=s.symbols("u v c d e")
F=y**2+sum(h*g for h,g in zip(v,[y*z,y,z*z,z,s.S.One]))
G=F-z*F.diff(z)/5
U=F.diff(y)
N=(y-p)*(1+4*U*(y*U-G))-8*(G*G-y)
H=s.Poly(N,z).rem(s.Poly(z**4-F.diff(z)/5,z)).as_expr()
sol={}
for f,x in zip(v,[y**3*z,y**3,y**2*z**2,y**2*z,y**2]):
    eq=s.Poly(H.subs(sol),y,z).coeff_monomial(x)
    assert s.Poly(eq,f).degree()==1 and s.Poly(eq,f).LC().is_number
    sol[f]=s.solve(eq,f)[0]
print("F coefficients",sol)
F=F.subs(sol)
assert s.expand(81*F-81*y*y+90*a*y*z+54*b*y-5*a*a*z*z+3*b*b)==0
r=s.Poly(H.subs(sol),y,z)
assert r.coeff_monomial(y*z**2)==-64*a**2*b/81
print("Remainder after b=0:",s.factor(r.as_expr().subs(b,0)))
assert s.expand(r.as_expr().subs(b,0)-(9*y-a*z)*(256*a**5+59049)/59049)==0

a,b,c,d,u=s.symbols("a b c d u")
z=u**4+b*u**2+c*u+d
t=u**5+5*b*u**3/4+5*c*u**2/4+(5*d/4+5*b*b/32)*u+5*b*c/16
eq=s.expand(z**5-t**4+10*a*t**2*z/9-5*a*a*z**2/81-t)
assert s.Poly(eq,u).degree()==14
print("degree 14,13",s.factor(eq.coeff(u,14)),s.factor(eq.coeff(u,13)))
assert s.Poly(eq.subs(c,0),u).coeff_monomial(u**5)==-1
r=eq.subs({d:3*b*b/8,a:-9*b**3/32-9*c*c/16}).expand()
assert r.coeff(u,14)==r.coeff(u,13)==0
print("degree 12,10",s.factor(r.coeff(u,12)),s.factor(r.coeff(u,10)))
assert s.expand(256*(17*b*r.coeff(u,12)-5*r.coeff(u,10)))==-110*b**2*c**2
assert s.expand(r.subs(b,0)+u**2*(5*c+4*u**3)*(c**5+64)/256)==0
print("last identity",s.factor(r.subs(b,0)))
assert s.rem(s.expand((256*a**5+59049).subs(a,-9*c*c/16)),c**5+64,c)==0
print("necessity and substitution identities checked")
