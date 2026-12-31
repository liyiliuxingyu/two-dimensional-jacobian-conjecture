"""Exact exclusion at j=2, z=1. Construct integer certificate and two cross-checks."""
import math
import sympy as sp
from sympy.polys.matrices import DomainMatrix
w,a,b,d=sp.symbols("w a b d")
def dx(g):
    return sp.diff(g,w)
def co(g,i):
    return sp.expand(g).coeff(w,i)
def residual(C,H):
    return sp.expand(C*H+3*w*dx(C)*H-2*w*C*dx(H)-1)
C=1+a*w+b*w**2+d*w**3
H=sp.Integer(1)
for i in range(1,6):
    H+=co(residual(C,H),i)*w**i/(2*i-1)
assert sp.expand(3*residual(C,H)-(4*a*b*d-3*b**3+24*d**2)*w**6
                 -2*d*(12*a*d-5*b**2)*w**7)==0
C=C.subs({a:15,b:72,d:144})
h=w*H.subs({a:15,b:72,d:144})
assert residual(C,sp.cancel(h/w))==0
print("normalized",C,h)

r0,r1,g0,g1=sp.symbols("r0 r1 g0 g1")
R=r0+r1*w
T=sp.expand(dx(C)*R-C*dx(R)/2)
A=sp.expand(w**3*T**2)
H0=sp.expand(A*dx(C)-dx(A)*C)
H=sp.expand((g0+g1*w)*C**2+sp.rem(H0,C**2,w))
assert sp.rem(H-H0,C**2,w)==0
V=sp.expand(6*A-4*C**2-3*h*H)
P=sp.Integer(0)
for i in range(11):
    P+=sp.expand((co(V,i)-sum((1+7*k-2*i)*C.coeff(w,k)*P.coeff(w,i-k)
                               for k in range(1,min(i,3)+1)))/(1-2*i))*w**i
W=sp.expand((C+5*w*dx(C))*P-2*w*C*dx(P)-V)
eq=[co(W,i) for i in (11,12)]
det=sp.Matrix(eq).jacobian([g0,g1]).det()
assert det.is_Rational and det!=0
sol=sp.solve(eq,[g0,g1],dict=True)[0]
assert sp.expand(W.subs(sol))==0
print("linear determinant",det,"g0",sol[g0],"g1",sol[g1])
P,H=[sp.expand(f.subs(sol)) for f in (P,H)]
E=sp.Poly(sp.expand(P*H-w**5*T**4+4*w**2*C**2*T**2+4*H.coeff(w,0)*C**4),w)
assert E.nth(0)==0 and E.degree()==17
terms=[(i,j-i) for j in (0,2,4) for i in range(j+1)]
M=sp.Matrix([[sp.Poly(E.nth(l),r0,r1).nth(*m) for m in terms] for l in range(1,9)])
assert M[:,1:].det()==sp.Rational(43676406582136933769791959510024192,3125)
v=M.nullspace()[0]
assert v[1]*v[3]!=v[2]**2
print("minor",M[:,1:].det(),"defect",v[1]*v[3]-v[2]**2)

# Use only three coefficients for the remaining two checks.
B=[sp.Poly(E.nth(i),r0,r1,domain=sp.QQ).clear_denoms(convert=True)[1].primitive()[1]
   for i in (1,2,3)]
u,v=sp.symbols("u v")
U=[sum(c*u**a*v**((a+b)//2) for (a,b),c in f.terms()) for f in B]
for f,g in zip(B,U):
    assert sp.cancel(g.subs({u:r0/r1,v:r1**2})-f.as_expr())==0
res=[sp.Poly(sp.resultant(U[0],f,v),u) for f in U[1:]]
assert res[0].gcd(res[1]).degree()==0
print("resultant degrees",*[g.degree() for g in res],"gcd degree 0")
cols=[(i,h-i) for h in range(0,7,2) for i in range(h+1)]
rows=[(i,h-i) for h in range(0,11,2) for i in range(h+1)]
M=sp.Matrix([[f.as_dict().get((a-i,b-j),0) for f in B for i,j in cols] for a,b in rows])
rhs=sp.eye(len(rows))[:,0]
R,piv=DomainMatrix.from_Matrix(M.row_join(rhs)).to_field().rref()
assert M.cols not in piv
X=sp.zeros(M.cols,1)
for k,i in enumerate(piv):
    X[i]=R.to_Matrix()[k,-1]
assert M*X==rhs
den=math.lcm(*(int(x.q) for x in X))
cert=[sum(den*X[k*len(cols)+h]*r0**a*r1**b for h,(a,b) in enumerate(cols))
      for k in range(3)]
assert sp.expand(sum(p*f.as_expr() for p,f in zip(cert,B)))==den
print("identity",M.shape,len(piv),sum(bool(x) for x in X),"terms")
for i,(p,f) in enumerate(zip(cert,B),1):
    print(f"E{i}",f.as_expr())
    print(f"L{i}",p)
print("constant",den)
