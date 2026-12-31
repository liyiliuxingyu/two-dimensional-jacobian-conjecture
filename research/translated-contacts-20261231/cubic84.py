"""Exact polynomial operations on the cubic and quartic of G5397--5400."""
from sympy import Matrix, Poly, diff, discriminant, expand, symbols
if not __debug__:
    raise RuntimeError("Enable assertions")

p,u,v,w,x,y,c,h,i,j,k,z = symbols("p u v w x y c h i j k z")


def check(expr):
    assert expand(expr) == 0, expr


def F(x,y):
    return x**3-3*x-y**2


a = -3*(v**2-c)
b = 2*v**3+h*v**2+i*v+j
disc = Poly(4*a**3+27*b**2,v)
check(disc.nth(5)-108*h)
check(disc.nth(4).subs(h,0)-108*(i+3*c))
check(disc.nth(3).subs({h:0,i:-3*c})-108*j)
chosen = {h:0,i:-3*c,j:0}
check(disc.as_expr().subs(chosen)-27*c**2*(4*c-3*v**2))
check(((w+v)**3+a*(w+v)+b).subs(chosen)-w*(w**2+3*v*w+3*c))
print("cancellation: degrees 2,3 survive the discriminant test before factoriality")
E = 3*(u**2-1)-2*p*v
Q = p**4-6*x*p**2-8*y*p-3*x**2+12
X, Y = p**2-2*u, p*(3*u-p**2)-v
forward = {x:X,y:Y}
back = {u:(p**2-x)/2,v:(p**3-3*x*p)/2-y}
for t in (x,y):
    check(forward[t].subs(back)-t)
for t in (u,v):
    check(back[t].subs(forward)-t)
check(E.subs(back)+Q/4)
check(Q.subs(forward)+4*E)
check(diff(Q,p).subs(forward)-8*v)
check(F(X,Y)-F(u,v)-(p**2-3*u)*E)
check(discriminant(Q,p)+110592*(F(x,y)**2-4))
check(Matrix([E,X,Y]).jacobian([u,v,p]).det()+4*v)
print("quartic discriminant: -110592*(F^2-4); determinant: -4*v")
for eps in (-1,1):
    check(Q.subs({x:eps,y:0})-(p**2-3*eps)**2)
    f,g = (expr.subs({u:eps,v:0}) for expr in (X,Y))
    check(F(f,g)+2*eps)
    check(g-p*(eps-f))
    assert Poly(diff(f,p),p).gcd(Poly(diff(g,p),p)).degree() == 0
for n in range(1,25):
    mat = Matrix([E,X,Y]).subs(v,z**n).jacobian([u,z,p])
    check(mat.det()+4*n*z**(2*n-1))
print("nodal parameters: both signs; power substitution Jacobians: 1..24")
