"""G6556--6566. Identities for morphisms between explicit surfaces."""
from sympy import symbols, diff, expand, cancel, Matrix, chebyshevt, chebyshevu, Poly

x,y,z,D,u,T,c,b,w,Z,L = symbols("x y z D u T c b w Z L")
def jac(f,g,a,r):
    return cancel(Matrix([f,g]).jacobian([a,r]).det())

assert expand((1-2*D*u)**2-1+4*u*D*(1-D*u)) == 0
assert cancel(2*D*(1-D*u)/(1+1-2*D*u)-D) == 0
assert cancel(2*(1-(1-2*D*u))/(4*u)-D) == 0
for n in range(1,38):
    f,g=chebyshevt(n,Z),chebyshevu(n-1,Z)
    assert expand(f**2-1-(Z**2-1)*g**2) == 0
    assert expand(diff(f,Z)-n*g) == 0
print("inverse formulas and 37 Chebyshev identities matched")

w1=L+2/x**2
z1=x+x**3*y
d1=z1**2
t1=cancel(z1*(1-d1*w1))
u1=cancel(w1*(2-d1*w1))
assert all(Poly(f,x,y,L).total_degree()>0 for f in (t1,d1,u1))
assert expand(t1**2-d1*(1-d1*u1)) == 0
assert expand(u1.subs(x,0)+2*L+8*y) == 0
assert cancel(jac(u1,d1,x,y)/t1+16) == 0
assert cancel(u1*x**4-2*(L*x**2+2)*x**2+d1*(L*x**2+2)**2) == 0
print("regular conic lift, center and determinant -16 matched")

B=-2+x**2*y
zz=x*(B**2-1)/2
ZZ=B*(B**2-3)/2
uu=4*y-x**2*y**2
assert expand(ZZ**2-1+zz**2*uu) == 0
assert expand(uu*x**3-3*x+2*zz) == 0
assert cancel(jac(uu,zz,x,y)/ZZ-6) == 0
assert cancel((1+ZZ)/(2*zz**2)-(B+2)/(x**2*(B+1)**2)) == 0
print("regular cubic lift, first chart and determinant 6 matched")
print("No polynomial pair on either surface is assumed to exist.")
