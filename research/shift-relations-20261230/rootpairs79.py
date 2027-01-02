"""Two conjugate pairs. Integer polynomial coefficient balls and exact signs."""
from flint import fmpz_poly as P
from dataclasses import dataclass
from fractions import Fraction

L = 10**35
rad = 1000
xi = (43236105776692636414177790520182212,22224359403046645679224025821671055)
eta = (6763894223307363585822209479817788,62619397609060862243391627788101651)
assert 0 < eta[0]-rad and eta[0]+rad < xi[0]-rad
assert min(xi[1],eta[1])>rad

def abscoef(a):
    return P([abs(x) for x in a.coeffs()])

@dataclass(frozen=True)
class Ball:
    # Encloses each coefficient of a real polynomial.
    p: P
    r: P
    def __add__(a,b):return Ball(a.p+b.p,a.r+b.r)
    def __neg__(a):return Ball(-a.p,a.r)
    def __sub__(a,b):return a+(-b)
    def __mul__(a,b):
        if isinstance(b,int):return Ball(a.p*b,a.r*abs(b))
        return Ball(a.p*b.p,abscoef(a.p)*b.r+a.r*(abscoef(b.p)+b.r))
    __rmul__=__mul__
    def der(a):return Ball(a.p.derivative(),a.r.derivative())
    def positive(a):
        # t in [0,1]. Discard all positive coefficients except the constant.
        return a.p[0]+sum(min(v,0) for v in a.p.coeffs()[1:])-a.r(1)>0

def point(v):return Ball(P([v]),P([]))
def root(c):return tuple(Ball(P([u]),P([rad])) for u in c)
def mul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u
def scale(c,a):return c*a[0],c*a[1]
def der(a):return a[0].der(),a[1].der()
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def horner(a,z,T):
    w=(point(a[0]),point(0))
    h=1
    for b in a[1:]:
        h*=T
        x,y=mul(w,z)
        w=x+point(h*b),y
    return w

def isolate(c):
    z=Ball(P([c[0],L]),P([])),point(c[1])
    v=horner([32,-32,24,-12,3],z,L)
    assert all(t.r.is_zero() for t in v)
    norms=[Fraction(sum(int(a.p[j])**2 for a in v), L**8) for j in range(5)]
    r=Fraction(rad,L)
    assert norms[0]<r**2 and norms[1]>4 and all(i<200**2 for i in norms[2:])
    assert r+sum(200*r**i for i in range(2,5))<2*r
    print("one root",c,"over",L,"radius",r)
for c in [xi,eta]:isolate(c)

# Put d=(a+t)/m.  C, C', ... are scaled by (m L)^3.
# D_j = C^j (log C)^(j) for j>=1, primes taken in d.
def jet(c,a,m):
    z=tuple(b*Ball(P([4*m-a,-1]),P([])) for b in root(c))
    C=horner([1,-3,6,-6],z,L*m)
    C1=scale(m,der(C))
    bar=(C[0],-C[1])
    den=mul(C,bar)[0]
    D=C1
    U=bar
    ans=[]
    for j in range(1,4):
        D=sub(scale(m,mul(der(D),C)),scale(j,mul(D,C1)))
        U=mul(U,bar)
        v=mul(D,U)
        for _ in range(3-j):v=scale(den,v)
        ans.append(v)
    return den,den*den*den*den,ans

def check(a,m):
    p,H,X=jet(xi,a,m)
    q,K,Y=jet(eta,a,m)
    A,A1,A2=[t[1]*K for t in X]
    B,B1,B2=[t[1]*H for t in Y]
    E,E1,E2=[y[0]*H-x[0]*K for x,y in zip(X,Y)]
    T=H*K
    W=A*E1-A1*E
    W1=A*E2-A2*E
    F=A*B1-A1*B
    F1=A*B2-A2*B
    # W, F each scaled by T^2, W1 and F1 are scaled derivatives
    pol=[p,q,T,A,T-A,B,2*T-B,T-E,T+E,W,F*W1-F1*W]
    return [i for i,Pj in enumerate(pol) if not Pj.positive()]

def prove(a,m):
    fail=check(a,m)
    if not fail:return 1,m
    assert m<256,(a,m,fail)
    n,u=prove(2*a,2*m)
    k,v=prove(2*a+1,2*m)
    return n+k,max(u,v)
print("leaves and largest denominator",*prove(0,1))
print("0 < A < 1, 0 < B < 2, -1 < E < 1, W > 0, F W' - F' W > 0")
