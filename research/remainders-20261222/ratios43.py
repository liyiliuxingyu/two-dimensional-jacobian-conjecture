"""G1576-1579 and G1584-1586. Exact polynomial and Laurent checks."""
from sympy import Symbol, symbols, Rational as R, expand, cancel, diff, Poly


def check(x):
    assert cancel(x) == 0


def jac(P, Q, u, v):
    return diff(P,u)*diff(Q,v)-diff(P,v)*diff(Q,u)


g,w,A,c = symbols("g w A c")
B = sum(Symbol("b%d" % i)*w**i for i in range(1,5))
C = c*w**-2
r = A*w**4*g**2+B*g+C
W = R(3,8)*(A*w**4*g+B)*(A*w**4*g**2+B*g+2*C)
check(W*g-R(3,8)*(r**2-C**2))
X,Y,G = symbols("X Y G")
P = X**3 + R(3,2)*X*Y + G
Q = X**2+Y
check(jac(P,Q,X,Y)-R(3,2)*Y)
check(jac(P,Q,X,G)+2*X)
check(jac(P,Q,G,Y)-1)
# Use these three minors before substituting the original expressions.
H = R(-9,8)*c**2
nu = H*A
M = (A*(4+3*nu)*w**3*g**2 + (B.diff(w)+4*nu*B/w)*g
     + H*B**2/w**5 + 2*c*(nu-1)/w**3)
check(R(3,2)*r*jac(W,r,g,w)+2*W*W.diff(w)+r.diff(w)-M)
print("G1579a checked in C[g,w,1/w] for symbolic b1..b4")
v = Symbol("v")
expression = expand(4*v*(4+3*v)*B**2-(w*B.diff(w)+4*v*B)**2)
check(expression.coeff(w,8)+4*(v+2)**2*Symbol("b4")**2)
a0 = expression.subs(v,-2)
for j, k in enumerate([-26,-19,-12],2):
    bj = Symbol("b%d" % j)
    check(a0.coeff(w,j+1)-2*k*Symbol("b1")*bj)
    a0 = a0.subs(bj,0)
print("G1579b checked degree 8 and degrees 3,4,5")

a,b,x = symbols("a b x")
U = (a*x+b)*(a*x**2+b*x+2*c)/a**2
Z = a*x**2+b*x+c
K = R(3,8)*a**2*x
check(U*K-R(3,8)*(Z**2-c**2))
H = U**2+Z
D = U**3+R(3,2)*U*Z+K
J = Poly(cancel(2*H*D.diff(x)-3*H.diff(x)*D),x)
check(J.nth(1)+3*b*(a**3-32*c**2)/(8*a))
check(J.nth(2)+3*(a**3-6*c**2)/2)
print("G1584 linear and quadratic coefficients checked")
p,q,m,n,L,k,r,f = symbols("p q m n L k r f")
y = x**3 + p*x + q/x + f/x**3
rhs = expand(r*y+(L*x+k)*y.diff(x)+(m*x+n)**2*y.diff(x,2)/2)
for i, t in zip(range(3,-2,-1),[r+3*L+3*m*m,3*k+6*m*n,p*(r+L)+3*n*n,p*k,q*(r-L+m*m)]):
    check(rhs.coeff(x,i)-t)
print("G1586a five Laurent coefficients checked")
