"""Exact modular certificates in two weighted variables, all possible reductions."""
from flint import nmod_poly
from math import isqrt

def roots(q):
    N=2*q+1
    for p in range(1009,4096,2):
        if p<=2*N+1 or any(p%i==0 for i in range(2,isqrt(p)+1)):continue
        hs=[x for x in range(1,p) if ((1-2*N)*x**2+6*x+3)%p==0]
        if (len(hs)==2 and
            all(((1-2*N+j)*x+3)%p for x in hs for j in range(N))):
            return p,hs
    raise ArithmeticError("no split prime")

def test(p,h,q,r,D):
    N=2*q+1
    one=nmod_poly([1],p)
    zero=nmod_poly([],p)
    m=nmod_poly([0,1],p)
    zz={0:one,r:2*one,2*r:one,D:2*m,r+D:2*m,2*D:m*m}
    # A collision 2*r=D requires adding both terms.
    if D==2*r:zz[D]=one+2*m
    assert sum(zz.values(),zero)==(2*one+m)**2
    z=[zz.get(i,zero) for i in range(2*N+1)]
    z2={}
    for i,a in zz.items():
        for j,b in zz.items():z2[i+j]=z2.get(i+j,zero)+a*b
    inv=[pow(2*((1-2*N+k)*h+3),-1,p) for k in range(1,N)]
    H=[one*h]
    def quad(k):
        lo=max(0,k-N+1)
        x=2*sum((H[i]*H[k-i] for i in range(lo,(k+1)//2) if k-i<len(H)),zero)
        if k%2==0:x+=H[k//2]**2
        y=sum((a*H[k-i] for i,a in zz.items() if 0<=k-i<len(H)),zero)
        return (1-2*N+k)*x+6*y+3*z2.get(k,zero)
    for k in range(1,N):
        H.append(-quad(k)*inv[k-1])
    assert zero==0 and H[0]==h and quad(0)==0 and quad(1)==0 and quad(N-1)==0
    v=-quad(N)*pow((1-2*N)*h+3,-1,p)
    g=zero
    for k in range(N+1,2*N-1):
        F=quad(k)+v*((1-4*N+2*k)*H[k-N]+3*z[k-N])
        g=g.gcd(F)
        if g.degree()==0:return k-N
    raise AssertionError((p,h,q,r,D,g))

def single(p,h,q,D):
    # The only nonzero variable is the drop D, normalized to one.
    N=2*q+1
    if N%D:return 0
    L=N//D
    Z=[1,2,1]+[0]*(2*L)
    H=[h]
    def Q(n):
        return sum((1-2*N+n*D)*a*b+6*Z[i]*b+3*Z[i]*Z[n-i]
                   for i in range(n+1)
                   for a,b in [(H[i] if i<len(H) else 0,H[n-i] if n-i<len(H) else 0)])%p
    for k in range(1,L):
        H.append(-Q(k)*pow(2*((1-2*N+k*D)*h+3),-1,p)%p)
    v=-Q(L)*pow((1-2*N)*h+3,-1,p)%p
    for j in range(L+1,2*L):
        if (Q(j)+v*((1-4*N+2*j*D)*H[j-L]+3*Z[j-L]))%p:return j-L
    assert v==0
    return 0

from collections import Counter
from hashlib import sha256
count=Counter()
log=[]
for q in range(8,107):
    p,hs=roots(q)
    for h in hs:
        for D in range(2,q):
            a=single(p,h,q,D)
            b=test(p,h,q,1,D)
            count["axis",a]+=1
            count["affine",b]+=1
            log.append((q,p,h,D,a,b))
print("r=1 q=8..106; pairs with root",len(log))
for key,val in sorted(count.items()):print(*key,val)
print("all records",sha256(repr(log).encode()).hexdigest())
