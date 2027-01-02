"""Independent Laurent residue calculation for the trace matrix over QQ."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
import sympy as s

N=28
def scale(f,c):
    return [c*t for t in f]
def add(*fs):
    return [sum(v) for v in zip(*fs)]
def mul(f,g):
    return [sum(f[j]*g[i-j] for j in range(i+1)) for i in range(N+1)]
def const(c):
    return [F(c)]+[F(0)]*N
def inv(f):
    g=[F(1)/f[0]]
    for i in range(1,N+1):
        g.append(-sum(g[j]*f[i-j] for j in range(i))/f[0])
    return g
def power(f,n):
    g=const(1)
    for _ in range(n):
        g=mul(g,f)
    return g
def shifted(f,n):
    return ([F(0)]*n+f)[:N+1]
def in_x(c):
    return [sum(F(v)*5**i for i,v in enumerate(c) if k==2*(len(c)-1-i))
            for k in range(N+1)]

# x=5/u^2, z=Z/u^3; T=tau*u^10.
P=in_x([-111375,12825,-450,5])
Q=in_x([F(422364375,2),-22416750,850500,-12150,0,1])
Z=const(25)
for i in range(1,N+1):
    Z[i]=(P[i]-sum(Z[j]*Z[i-j] for j in range(1,i)))/F(50)
assert all(isinstance(c,F) for c in Z) and mul(Z,Z)==P
T=add(scale(Q,-1),scale(shifted(mul(P,Z),1),-2))
dT=[(i-10)*v for i,v in enumerate(T)]  # u^11*d(tau)/du
Dtau=scale(mul(Z,dT),F(-1,5))
Dx=scale(Z,2)
assert dT[0]==31250 and Dtau[0]==-156250
ids=[0]+list(range(2,16))
def mon(n):
    return const(5**(n//2)) if n%2==0 else scale(Z,5**((n-3)//2))
rows=[]
for f,k in [(Dtau,11),(scale(Dtau,5),13),(Dx,3)]:
    for j in range((15+k)//10+1):
        h=mul(mul(f,dT),power(inv(T),j+1))
        rows.append([-mul(mon(n),h)[n+k-10*j] if n+k>=10*j else F(0) for n in ids])
M=s.Matrix(rows)
assert M.shape==(8,15) and M.rank()==8
assert M.rref()[1]==(0,1,2,3,4,6,7,8)
print("matrix entry rows at pole orders 0 and 2:",M[:,0:2].tolist())
print("nonpivot orders",[ids[i] for i in range(15) if i not in M.rref()[1]])
# Build the space after division by solving directly on the lower pole spaces.
x=s.Symbol('x')
p=5*x**3-450*x**2+12825*x-111375
def basis(n):
    return (x**(n//2),0) if n%2==0 else (0,x**((n-3)//2))
def prod(r,v):
    a,b=r
    c,d=v
    return s.expand(a*c+b*d*p),s.expand(a*d+b*c)
def coords(e,n):
    return [s.expand(e[i%2]).coeff(x,i//2 if i%2==0 else (i-3)//2)
            for i in [0]+list(range(2,n+1))]
h=(x**2-85*x+1755,2)
W=[basis(n) for n in [0]+list(range(2,12))]
S=s.Matrix([coords(prod(h,v),15) for v in W]).T
V=(M*S).nullspace()
assert len(V)==7
ds=[tuple(sum(w[i]*c for w,c in zip(W,v)) for i in (0,1)) for v in V]
assert [max(i for i,c in enumerate([0]+coords(e,11)) if c) for e in ds]==[2,6,7,8,9,10,11]
idx=[p for p in combinations_with_replacement(range(6),2) if p!=(4,4)]
D=s.Matrix([coords(prod(ds[i],ds[j]),20) for i,j in idx])
value=D.det(method="domain-ge")
assert abs(value)==1348962471869869299159848701556809931250000
print("absolute determinant after omitting the square of the fifth element",abs(value))

import hashlib
data="\n".join(" ".join(map(str,row)) for row in M.tolist())+"\n"
print("trace matrix SHA256",hashlib.sha256(data.encode("ascii")).hexdigest())
