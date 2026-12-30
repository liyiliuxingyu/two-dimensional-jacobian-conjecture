from flint import fmpz_poly as Z,fmpz_mat as Mat,fmpq_poly as Q
from math import factorial,comb
from hashlib import sha256
t=Z([0,1])
M=t**4-20*t**3+180*t**2-840*t+1680
def derivative_term(p,j,k):
    # [y^k] (d/dy)^j (y*(y+t))^p
    i=j+k
    if i<p or i>2*p:return Z([])
    return (t**(2*p-i)*comb(p,i-p)*(factorial(i)//factorial(k)))%M
V=[sum(((-1)**j*derivative_term(4,j,k) for j in range(9)),Z([]))%M for k in range(9)]
assert V[:5]==[Z([])]*5 and V[-1]==1
W=V[5:]
print("W",*[str(c) for c in W])
def row(T,a,b):
    v=[(p*t**a)%M for p in [Z([])]*b+T]
    for m in reversed(range(3,len(v))):
        lead=v[m]
        for i in range(3):v[m-3+i]=(v[m-3+i]-lead*W[i])%M
    return [int(v[j][i]) for j in range(3) for i in range(4)]
def matrix(T):
    return Mat([row(T,i,j) for j in range(3) for i in range(4)])
mats=[matrix([derivative_term(3,j,k) for k in range(7)]) for j in range(7)]
def value(x):
    return sum((mats[j]*((-4)**j*(3+4*x)**(6-j)*(1+x)**j) for j in range(7)),Mat(12,12)).det()
l=[value(i) for i in range(73)]
x=Q([0,1]);s=Q([]);f=Q([1])
for j in range(73):
    s+=f*l[0]
    l=[b-a for a,b in zip(l,l[1:])]
    f=f*(x-j)/(j+1)
assert s(-1)==value(-1) and s(100)==value(100)
assert s.degree()==72 and s.denom()==1 and all(s[i]>0 for i in range(73))
print("integer coefficients all positive",len(s.coeffs()))
print("ascending integer list in decimal, comma separated",
      sha256(",".join(str(s[i]) for i in range(73)).encode()).hexdigest())

# Optional slower cross-check by nested resultants.
import sys
if "--nested" in sys.argv:
    import sympy as sp
    y,d,t=sp.symbols("y d t")
    P=y*(y+t)
    M=t**4-20*t**3+180*t**2-840*t+1680
    def projection(R):
        return sp.rem(sp.expand(R),M,t)
    V=projection(sum((-1)**j*sp.diff(P**4,y,j) for j in range(9)))
    W=sp.cancel(V/y**5)
    U=projection(sum((-4)**j*(4-d)**(6-j)*sp.diff(P**3,y,j) for j in range(7)))
    r=projection(sp.resultant(W,U,y))
    Z=sp.Poly(sp.resultant(M,r,t),d)
    assert Z.degree()==72
    for k in range(73):
        assert s(k)==int(Z.eval(sp.Rational(1,1+k))*(1+k)**72)
        assert (Z.eval(sp.Rational(1,1+k))*(1+k)**72).is_Integer
    print("nested resultants equal determinant polynomial")
