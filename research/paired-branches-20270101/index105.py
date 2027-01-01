"""G7028--7047. Determinants, period corrections and the short orbit."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from sympy import Matrix, Symbol, expand, prod, diff, factorial

if not __debug__:
    raise RuntimeError("Enable assertions")
nls=[(n,l) for n in range(8,15) for l in range(4,11)
     if l%4!=0 and l*(2*n-15)==2*(n-3)]
assert nls==[(8,10)]
print("Inner edge n, ell",nls)

y=Symbol("y")
def det_test(ns):
    n=sum(ns)
    bs=[-2,0,3,6][:len(ns)]
    a=5
    polys=[]
    for b,m in zip(bs,ns):
        for h in range(1,m+1):
            polys.append(expand(a*prod((y-c)**(v-(h if c==b else 0))
                                      for c,v in zip(bs,ns))))
    V=Matrix([[diff(y**j,y,l).subs(y,b)/factorial(l) for j in range(n)]
              for b,m in zip(bs,ns) for l in range(m)])
    D=Matrix([[f.coeff(y,j) for f in polys] for j in range(n)])
    value=prod((b-c)**(m*t) for b,m in zip(bs,ns)
               for c,t in zip(bs,ns) if c<b)
    assert V.det()==value and abs(D.det())==a**n*value
    jets=V*D
    offset=0
    for b,m in zip(bs,ns):
        for i in range(m):
            assert all(jets[offset+i,j]==0 for j in range(n) if not offset<=j<offset+m)
        offset+=m
    return 1
print("Confluent and partial-fraction determinant profiles",
      sum(det_test(ns) for h in (1,2,3) for ns in product(range(1,4),repeat=h)))

def frac(y):
    return y-y.__floor__()
def T(k,d,s,w):
    return k*d-2*sum((frac(F(h*w,s)) for h in range(1,k*d+1)),F())
zero=pos=short=0
for r,d,s,rho0 in product(range(1,5),range(1,8),range(1,8),range(-6,6)):
    if gcd(s,rho0)!=1 or d%s:
        continue
    rho=F(rho0,r*s)
    for k in (1,2,4):
        coeff=T(k,d,s,rho0)
        assert coeff==k*d//s
        # In each block the determinant loss includes the center orbit.
        for h in range(1,k*d+1):
            L=(r*h*rho).__floor__()
            assert sum(F(L-j,r) for j in range(r))==r*h*rho-F(r-1,2)-frac(h*r*rho)
        for eps in (1,-1):
            a=r*s*(eps-rho)
            if a<1:
                continue
            assert k*r*d*(rho-1)+coeff==-k*(a-1)*d/s+k*r*d*(eps-1)
            zero+=1
for u,v,d in product(range(2,10),range(2,10),range(1,7)):
    if gcd(u,v)!=1:
        continue
    for s in range(1,max(u,v)+1):
        if ((u+v)*d-1)%s or (u%s and v%s):
            continue
        for z in range(1,s+1):
            if gcd(z,s)!=1:
                continue
            w=(u+v)*z
            short_here=int(s>1 and v%s==0)
            assert (u*d-short_here)%s==0
            points=(u*d-short_here)//s+short_here
            assert T(u,d,s,w)==points-2*short_here*frac(F(u*z,s))
            def index(k):
                return (k*(k+u+v)*F(d*z,s)+T(k,d,s,w))/2
            for k in (0,1,4,7):
                assert T(k+s,d,s,w)-T(k,d,s,w)==d
                assert index(k+u+v)-index(k+u)-index(k+v)+index(k)==F(u*v*d*z,s)
            pos+=1
            short+=short_here
print("Zero contributions, positive periods, short orbits",zero,pos,short)
print("Finite checks for determinant and rounding formulas; no global realization assumed.")
