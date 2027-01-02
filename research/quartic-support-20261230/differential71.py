"""Exact checks for volume forms, contact bounds and the quintic change of level."""
import sympy as s
from itertools import product

u,w,p,q,A,B,X,x,b,y,v,D,C,L,m,M = s.symbols(
    'u w p q A B X x b y v D C L m M')
tau = p*u+q*w
f = A*u+B*w
P = s.Function("P")(tau)
Q = s.Function("Q")(tau)
U,V = Q+f*(m+u+w), P+f*(M+u*w)
base = {u:0,w:0}


def jac(h, k, a, z):
    return s.diff(h,a)*s.diff(k,z)-s.diff(h,z)*s.diff(k,a)


p1,q1 = [s.diff(h,X).subs(X,0) for h in [s.Function("P")(X),s.Function("Q")(X)]]
assert s.expand(jac(V,U,u,w).subs(base)-(p1*m-q1*M)*jac(tau,f,u,w))==0
print("Residue numerator from unrestricted first jets matched")
P = s.Function("P")(b)
g = s.Function("g")(b)
f = A*b**4*x**2+b**2*P*x+g
Y = 2*A*b**2*x+P
Delta = P**2-4*A*g
assert s.expand(Y**2-Delta-4*A*f)==0
assert s.cancel(jac(b,f,b,x)/(b**2*Y))==1
H = s.Function("L")(v)
b1 = H*b
v1 = D/v
assert s.cancel(jac(b1,v1,b,v)/(b1**2*M*y) + D/(v**2*H*M*b**2*y))==0
for power in range(1,8):
    fac = -D*H**(1-power)/(C*v**(m+2))
    assert s.simplify(jac(b1,v1,b,v)/(b1**power*fac*y)-C*v**m/(b**power*y))==0
print("Quadratic level and relative volume law checked, exponents 1 to 7")
z = s.symbols("z")
coeff = s.symbols("d1:6")
Delta = sum(c*b**i for i,c in enumerate(coeff,1))
pol = s.Poly(Delta.subs(b,L*b)+4*A*D/v-M**2*(Delta+4*A*v),b)
assert s.cancel(pol.nth(0)-4*A*D/v+4*A*M**2*v)==0
assert s.expand(pol.nth(5)-coeff[-1]*(L**5-M**2))==0
assert s.discriminant(A*z**2+X*z+g,z)==X**2-4*A*g
print("Constant and leading terms force L^5 = M^2 = D/v^2")
nam = {}
count = 0
for n in range(3,25):
    feasible = []
    for h,a,k,m in product(range(2,n),range(1,n),range(1,n),range(1,6)):
        if a>=h or k>n-h:
            continue
        count += 1
        if h-a>=1+k+m*(n-h):
            assert h>=4 and 2*h>=n+a+2
            if n<=5:
                feasible.append((h,a,k,m))
    if n<=5: nam[n]=feasible
assert nam=={3:[],4:[],5:[(4,1,1,1)]}
print("One matching root, inequality tests",count)
print("Survivors to degree five",nam)
