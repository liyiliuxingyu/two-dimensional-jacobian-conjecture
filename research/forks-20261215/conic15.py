"""G206. Plane conic model for row 13, (6,2). Computations in Q(i) and Q.
The input is the set of geometric necessary conditions in conic15.md.
"""
from sympy import (I, Poly, cancel, diff, expand, factor, gcd, groebner,
                   invert, solve, symbols)

x, y, z = symbols("x y z")
a, b, c, d, e, f, g, h, j = symbols("a b c d e f g h j")
G = 1 + 3*x**2 + 3*x**4
P0, Q0 = x**3*G**2, x**2*G*(1+x**2)
assert gcd(G,diff(G,x)) == 1 and gcd(G, diff(Q0,x)) == 1
assert expand(Q0**3 - P0**2 - x**12*G**3) == 0


def lift(poly):
    return expand(sum(v*x**(r%2)*(x*x+z)**(r//2) for (r,),v in Poly(poly,x).terms()))


def rem(poly):
    return Poly(poly,x,domain="EX").rem(Poly(G,x,domain="EX")).as_expr().expand()


def jac(p,q):
    return expand((3*p-z*diff(p,z))*diff(q,x) - (2*q-z*diff(q,z))*diff(p,x))


# The first correction to a lift of degree m has free restriction of degree 2m-4.
P1 = expand(x*G*(a+b*x**2+c*x**3+15*x**4))
Q1 = d+e*x+f*x**2+g*x**3+h*x**4+12*x**6
p = expand(lift(P0)+z*lift(P1-lift(P0).coeff(z,1)))
q = expand(lift(Q0)+z*lift(Q1-lift(Q0).coeff(z,1)))
alpha = rem(-Q1*invert(diff(Q0,x),G,x))
assert rem(Q1+alpha*diff(Q0,x)) == 0
term = alpha*diff(P1,x)+alpha**2*diff(P0,x,2)/2
p = expand(p+z**2*lift(rem(-term-p.coeff(z,2))+j*G))
assert rem(p.coeff(z,2)+term) == 0
for poly,deg,p0,p1 in [(p,6,P0,P1),(q,4,Q0,Q1)]:
    assert Poly(poly.subs(z,y-x*x),x,y).total_degree() == deg
    assert poly.coeff(z,0) == expand(p0) and poly.coeff(z,1)==p1

m = jac(p,q)
assert m.coeff(z,0) == expand(6*x**10*G**2)
assert m.coeff(z,2).coeff(x,0) == -a*d
assert m.coeff(z,1).coeff(x,2) == 2*a-3*d
assert m.coeff(z,1).coeff(x,3) == 0
assert m.coeff(z,1).coeff(x,4) == 18*a-2*b-30*d+3*f
assert m.coeff(z,1).coeff(x,5) == -4*c-12*e+6*g
# x -> -x, p -> -p reverses the sign of the degree-five term.
fix = {a:3*d/2, b:3*(f-d)/2, c:(6*g-12*e-6*I*d)/4}
rot = {e:I*e, g:I*g, j:I*j}
m = expand(m.subs(fix).subs(rot))
A = cancel(m.coeff(z,0)/x**10)
B = cancel(m.coeff(z,1)/x**5)
C = m.coeff(z,2)
D = m.coeff(z,3)
assert [q0.subs(x,0) for q0 in [A,B,C]] == [6,6*I*d,-3*d**2/2]
L = symbols("L")
def low(k):
    return expand(sum(B.coeff(x,r)*B.coeff(x,k-r) - 4*A.coeff(x,r)*C.coeff(x,k-r)
                      for r in range(k+1)).subs(h,10+f-d+d*L))


eq1=low(1)
j0=solve(eq1,j)[0]
eq2=expand(low(2).subs(j,j0))
g0=solve(eq2,g)[0]
assert low(0)==0 and expand(g0-e+9*L**2*d/16)==0
assert expand(eq1-eq1.coeff(j)*(j-j0))==0 and eq1.coeff(j).is_number
assert expand(eq2-eq2.coeff(g)*(g-g0))==0 and (eq2.coeff(g)/d).cancel().is_number
print("G206 first two pivots",eq1.coeff(j),eq2.coeff(g),"solution",j0,g0)

u,F,E = symbols("u F E")
def jets(poly,power):
    ans=[]
    for k in range(10):
        v=poly.coeff(x,k)/d**power
        v=expand(v.subs([(j,j0),(g,g0),(h,10+f-d+d*L)]))
        ans.append(expand(v.subs({e:d*E,f:d*F}).expand().subs(d,1/u)))
    return ans


def times(v,w):
    return [expand(sum(v[r]*w[k-r] for r in range(k+1))) for k in range(10)]


def plus(v,w,c0):
    return [expand(v0+c0*w0) for v0,w0 in zip(v,w)]


A,B,C,D = jets(A,0),jets(B,1),jets(C,2),[0]*5+jets(D,3)[:5]
# Mod x^10, after eliminating the leading two equations, the cubic
# discriminant divided by its unit factor gives C*(B^2-4AC)+2ABD.
disc = plus(times(B,B),times(A,C),-4)
obstruction = plus(times(C,disc),times(D,times(A,B)),2)
assert not any(obstruction[:3])
eqs=[]
for k in range(3,10):
    pol=Poly(expand(obstruction[k]/I**k),F,E,u,L,domain="QQ")
    assert not pol.is_zero
    eqs.append(pol.primitive()[1].as_expr())
    print(k,pol.total_degree(),len(pol.terms()))
gb=groebner(eqs,F,u,E,L,order="grevlex",domain="QQ")
assert [r.as_expr() for r in gb.polys]==[1]
print("G206 QQ",gb)
