"""G161c,d: residual Bezoutian and y-adic coefficients in the plane."""
import sympy as sy

v,V,q,Q,m,n,h=sy.symbols("v V q Q m n h")
a=m*v**2+n*v**3
b=-v**2+h*v**3
g=q**3+a*q+b
def row(h):
    k=h.subs(v,V)
    return [sy.cancel((h-k)/(v-V)),sy.cancel((k-k.subs(q,Q))/(q-Q))]

def reduce_four(h):
    R=sy.Poly(sy.expand(h),v,q,V,Q)
    return sum(c*v**i*q**j*V**k*Q**l for (i,j,k,l),c in R.terms()
               if max(i,j,k,l)<2)

B=reduce_four(sy.Matrix([row(g),row(g.diff(q))]).det())
assert sy.expand(B-(v+V)*(-3*(q+Q)+2*m*q*Q)-v*V*(3*h*(q+Q)+2*n*q*Q))==0
mon=[1,q,v,q*v]
mon1=[1,Q,V,Q*V]
P=sy.Poly(B,v,q,V,Q)
M=sy.Matrix([[P.coeff_monomial(i*j) for j in mon1] for i in mon])
assert M.det()==81
print("G161c determinant", M.det(), "xi order",3+2*16-10)

x,y,A,u,v,w,r,h,k,a,b,c=sy.symbols("x y A u v w r h k a b c")
t=y*y-x**3-A*x
X=t**4-4*x*t*t+4*y*t-x*x+u*t**3+v*x*t+w*y+r*t*t+h*x+k*t
Y=t**3-3*x*t+2*y+a*t*t+b*x+c*t
# Differentiate formal coefficient lists directly, using convolution.
def coeff(p):
    return [p.nth(i) for i in range(p.degree()+1)]
F,G=[coeff(sy.Poly(H,y)) for H in (X,Y)]
def J(i):
    return sy.expand(sum(n*d*f.diff(x)-j*f*d.diff(x)
                     for j,f in enumerate(F) for n,d in enumerate(G)
                     if j+n==i+1))
alpha=2*(-8*a-4*b+9*u+3*v)
beta=-2*(-2*a*v+3*b*u+4*c-6*r-3*h)
assert all(J(i)==0 for i in range(8,len(F)+len(G)-2))
assert sy.expand(J(7)-alpha)==0
assert sy.expand(J(6)-4*(A+3*x*x))==0
assert sy.expand(J(5)-(beta-36*x-3*alpha*(x**3+A*x)))==0
assert J(4).subs({A:0,x:0})==28
assert sy.discriminant(12*x*x-36*x+28,x)==-48
print("G161d J7, J6, J5, J4(0,0)", J(7),J(6),sy.factor(J(5)+3*alpha*(x**3+A*x)),28)
