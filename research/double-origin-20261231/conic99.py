"""G6532--6552. Verify chart formulas and finite polynomial examples."""
from sympy import symbols, diff, expand, cancel, Matrix, Poly, Rational as Q

x,y,z,u,c,t,b,d,w,L,m,v,A,C = symbols("x y z u c t b D w L M v A C")
def jac(f,g,a,r):
    return cancel(Matrix([f,g]).jacobian([a,r]).det())

H = 1+c*z/2
Z = 2*z**2*v-H
U = -4*v*(z**2*v-H)-c**2/4
assert expand(Z**2-1-c*z+z**2*U) == 0
assert expand(diff(U,v)+4*Z) == 0
Z1 = b*(b**2-3)/2
U1 = (4-b**2)/t**2
z1 = t*(b**2-1)/2
assert cancel(1-z1**2*U1-Z1**2) == 0
assert cancel(jac(U1,z1,t,b)-6*Z1/t**2) == 0
U2 = 2/t-z**2/t**2
T2 = z*(1-z**2/t)
assert cancel(T2**2-z**2*(1-z**2*U2)) == 0
assert cancel(jac(U2,z**2,t,z)+4*T2/t**2) == 0
print("two charts, cubic parametrization and conic square root OK")

J = d*L**2-2*L+u
assert expand(J.subs(u,2*w-d*w**2)-(L-w)*(d*(L+w)-2)) == 0
assert expand((L**2-w**2)*m**2+2*c*L*m+c**2
              -((L-w)*m+c)*((L+w)*m+c)) == 0
assert cancel((J*m**2+2*c*(d*L-1)*m+c*c*d).subs(
    {u:2*w-d*w**2,m:c/(w-L)})) == 0
print("minimal relation, divisor and reduction OK")

# Check all first and second exponent cases up to a finite bound.
counts = [0,0,0]
for a in range(2,17):
    for s in range(a):
        rows = [(3, x**s, min(2*s,a), 0)]
        if 2*s == a:
            rows += [(2,x**s+x**j,s+j,1) for j in range(s+1,a)]
            if a == 2:
                rows.append((2,x,4,2))
        for cc,gamma,price,case in rows:
            G = Poly((2*x**a+cc)*(gamma+x**(a+1)*y)**2-2*x**a,x,y)
            assert min(i for (i,j) in G.monoms()) == price
            assert G.degree(x)-price == 3*a+2-price >= a+2
            assert (price==2*a) == (case==2)
            counts[case]+=1
    rad = 2*x**a/(2*L*x**a+c)
    # d(z^-1)/dx from z^2=rad, divided by z.
    assert cancel(-diff(rad,x)/(2*rad**2)+Q(a,4)*c*x**(-a-1)) == 0
print("content samples (ordinary, cancellation, equality)", *counts)
print("The samples are local formulas. Existence of a Keller map is not tested.")
