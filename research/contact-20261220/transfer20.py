"""Independent symbolic checks for G339-342. No search over Keller maps."""
import sympy as s

if not __debug__:
    raise RuntimeError("Assertions required")


def equal(a,b):
    assert s.cancel(a-b)==0


def det(p,q,u,v):
    return s.diff(p,u)*s.diff(q,v)-s.diff(p,v)*s.diff(q,u)


# Model cusp, with arbitrary nonzero leading unit a.
u,v,t,a=s.symbols("u v t a")
G=a*(u*v-v**3/3)
D=G.subs(u,t**2)
equal(D-D.subs(v,t),-a*(v-t)**2*(v+2*t)/3)
equal((u-v**2).subs({u:t**2,v:-2*t}),-3*t**2)
print("cusp leading residual",s.factor((D-D.subs(v,t))/(v-t)**2))

k=s.Symbol("k")
for m,h0,delta in [(1,-k-1,k+3),(2,1-2*k,2*k),(-1,k-5,k-7),(-2,2*k-15,2*k-16)]:
    d=2*abs(m)
    n=s.sign(m)*(5-2*m)
    equal(m*n-d*(2-m),abs(m))
    b=m*k+d*(2-m)
    h=1-b
    q=s.expand((2-b)*(1+b)/m)
    V=s.Matrix([[h,m],[q,b]])
    assert (V**2-V-2*s.eye(2)).applyfunc(s.expand)==s.zeros(2)
    equal(h,h0)
    equal(q-(k+n)*h,delta)
    print("signed order",m,"degree",d,"exponent",n,"h0",h,"delta",delta)
    if m==-1:
        assert V.subs(k,7)==s.Matrix([[2,-1],[0,-1]])

X,T,c=s.symbols("X T c")
H=T**2-c*X**3
xi=X+4*H/(c*X**2)
eta=T*(1-8*H/(c*X**3))
equal(eta**2-c*xi**3,-27*H)
equal(det(xi,eta,X,T),-27)
equal(X**3-xi*X**2+4*H/c,0)
print("quotient H factor",s.cancel((eta**2-c*xi**3)/H),"Jacobian",s.cancel(det(xi,eta,X,T)))

x,y,r1,r2,r3=s.symbols("x y r1 r2 r3")
R=r1/x+r2/x**2+r3/x**3
A=1/x
B=x**2*(y-R)
equal(det(A,B,x,y),-1)
U=s.expand(xi.subs({X:A,T:B}))
V=s.expand(eta.subs({X:A,T:B}))
equal(det(U,V,x,y),27)
equal(U.coeff(x,-1),-3)
equal(V.coeff(x,-1),-9*r3)
assert s.Poly(s.expand(x*U),x) and s.Poly(s.expand(x*V),x)
# Shift away the pole, then the constant value of V. Work at fixed t=1/U.
S=s.expand(V-3*r3*U)
V0=S.coeff(x,0)
assert not V0.has(y)
L=s.expand(S-V0)
linear=-3*L.coeff(x,1)
assert not linear.has(y)
# U=-3/x+u0+..., so x=-3t-3u0*t^2+... .
quad=s.expand(9*L.coeff(x,2)-3*U.coeff(x,0)*L.coeff(x,1))
equal(s.diff(quad,y),81)
print("pole coefficient pair",-3,-9*r3)
print("linear coefficient",linear)
print("first varying coefficient derivative",s.diff(quad,y))
