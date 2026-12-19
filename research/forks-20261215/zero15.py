"""Q205l. Shift at zero reduction of S/2. Exact identities over QQ."""
import sympy as s
if not __debug__:
    raise RuntimeError("Assertions required")

n,p,q,T,d,R,w,B=s.symbols("n p q T d R w B")
g=-5*R/9-65*d**2/6
H=2*R/3+25*d**2
A=g*w**2
X=1+B+A
S=p*B+q*B**2+d*w*(1+T*B)+R*w**2+X*A+H*w**2*B
def theta(U):
    return w*U.diff(w)+n*B*U.diff(B)
F=s.expand((2*S-X**2)*(theta(S)-X*theta(X)) - 3*S**2
           +S*(d*w+6*X**2-3*X)-2*d*w*X**2-R*d*w**3-3*X**4+3*X**3-R*w**2*X)
res=F.subs({d:0,R:0})
# With no d,R the coefficients other than a01 and a02 vanish,
# by the identities checked separately below.
N=3*(q-1)**2/(2*q-1)**2
P=3*q/(q+1)
a01=(n-3)*(1-p)
a02=3*q*(q**3+q**2+q-2)/((q+1)**2*(2*q-1))
assert s.cancel((res-a01*B-a02*B**2).subs({n:N,p:P}))==0
gap=3*q**3*(q-2)/((q+1)**2*(2*q-1))
assert s.cancel((a02-a01-gap).subs({n:N,p:P}))==0

E=(F-res).subs({n:3,p:0,q:0,T:-3})
E=s.expand(E-12*d*w*(B**2+B**3)-R**2*w**4)
# Each displayed remainder term has value strictly above
# min(a+2, 2*rho), for any a,rho>1.
def check(i,j,v):
    if i>=1 and v+i-1+j>=2 and i+j>1:
        return
    if j>=2 and v+i+j-2>=0 and (i+j>2 or v>0):
        return
    raise AssertionError((i,j,v))

terms=s.Poly(E,d,R,w,B,domain=s.QQ).terms()
for (i,j,_,_),c in terms:
    check(i,j,s.multiplicity(2,c))
print("Q205l shifted coefficients beyond min(a+2,2*rho)",len(terms))

# This includes mixed terms from n-3, p, q, T+3. Their weights
# are at least nu(n-3)-1. The remaining weight exceeds one.
entries=s.Poly((F-res).subs({n:3+n,T:-3+T}),n,p,q,T,d,R,w,B,domain=s.QQ).terms()
count=0
for (u,v,z,r,i,j,_,_),c in entries:
    if u+v+z+r:
        assert i+j>0 and i+j+s.multiplicity(2,c)>=1
        count+=1
print("Q205l mixed terms exceeding nu(n-3)",count)
