"""Homogeneous layers 2--5 for h = 2 mod 3. Needs python-flint 0.9.0.
The first two generators are reused as x,y after homogenization.
No root is found numerically and no polynomial zero is sampled.
"""
from flint import fmpz_mpoly_ctx
from functools import cache
from math import comb

S=fmpz_mpoly_ctx.get(['u','b','h','w'])


def put(n): return S.constant(n) if type(n)==int else n

class F:
    """Reduced fraction in four integer polynomial variables."""
    __slots__=("n","d")
    def __init__(self,n,d=1):
        n=put(n)
        d=put(d)
        assert d
        if not n:
            self.n=S.constant(0);self.d=S.constant(1)
        else:
            g=n.gcd(d)
            if d.leading_coefficient()<0:g=-g
            self.n=n//g; self.d=d//g
    def __add__(self,y):
        if not isinstance(y,F):return F(self.n+put(y)*self.d,self.d)
        return F(self.n*y.d+self.d*y.n,self.d*y.d)
    __radd__=__add__
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return -self+y
    def __neg__(self):return F(-self.n,self.d)
    def __mul__(self,y):
        if not isinstance(y,F):return F(self.n*put(y),self.d)
        return F(self.n*y.n,self.d*y.d)
    __rmul__=__mul__
    def __truediv__(self,y):
        if not isinstance(y,F):return F(self.n,self.d*put(y))
        return F(self.n*y.d,self.d*y.n)
    def __rtruediv__(self,y):return F(put(y)*self.d,self.n)
    def __pow__(self,i):return F(self.n**i,self.d**i) if i>=0 else F(self.d**(-i),self.n**(-i))
    def __bool__(self):return bool(self.n)
    def __eq__(self,y):return not(self-y)
    def __repr__(self):return "("+str(self.n)+")/("+str(self.d)+")"

u,b,h,w=map(F,S.gens())
one,zero=F(1),F(0)

d=one
e=u
n=2*w+h+1
alpha=w+h/3
H=1-4*b
T=H/(2*alpha-n+1)
beta=alpha-one/3
Lam=-3*b*H
g=-n*(b*d*d-4*b*d*e+e*e)/(6*H)

@cache
def coeff(row,j,k):
    """Coefficient at n-k of A/F^j or B/F^j."""
    assert j>=0 and 0<=k<=8
    if j==0 and k==0:
        return b if not row else -b*d+2*b*e
    if j==0 and k==1:
        return -2*b if not row else 2*b*d-e
    q=(alpha-1 if row==0 else beta)-j+1
    if k>=2:
        z=n+2-k
        return (z*coeff(row,j,k-2)-(q-z)*coeff(row,j,k-1))/(b*(2*q-z))
    r=n*coeff(row,j-1,0)
    s=(2*q-n+1)*coeff(row,j-1,1)
    u0=(2*b*s-r)/(4*b-1)
    v=(2*r-s)/(4*b-1)
    return u0/q if k==1 else coeff(row,j-1,0)-(u0+b*v)/q

def choose(x,j):
    p=one
    for i in range(j):
        p=p*(x-i)/(i+1)
    return p

def level(i,k,c=zero,z3=zero,z4=zero):
    """Return J_(i,k) for 2 <= i <= 5 in the d=1 polynomial representation."""
    assert 2<=i<=5
    total=zero
    for j,p,r,a in [(0,1/alpha,0,-1),(1,one,1,0),(3,z3,0,0),(4,z4,1,1)]:
        if i<j or not p:continue
        for l in range((i-j)//2+1):
            q=i-j-2*l
            scale=p*choose(alpha-F(j)/3,q+l)*comb(q+l,l)
            for s in range(q+1):
                v=scale*comb(q,s)*d**(q-s)*e**s
                for t in range(l+1):
                    total+=v*comb(l,t)*c**(l-t)*g**t*coeff(r,a+q+l,k+s+t)
    return total
c=w*g*T/b-level(2,2)
assert level(2,2,c)==w*g*T/b and level(2,1,c)==0 and level(2,0,c)==w*g*H/n
z3=-level(3,2,c)
R3=-3*(n-1)*level(3,1,c,z3)
def rows(z4=zero):
    def z(i,k):
        return level(i,k,c,z3,z4)
    return [z(4,3)-choose(w,2)*(g/b)**2*T,z(4,2),z(5,3),
        3*(n-2)*z(5,2)+(3*(n-3)-3*alpha+5)*z(5,3)+2*d*(n-2)*z(4,2)+R3*(w-1)*g/b]
v=rows()
r=[x-y for x,y in zip(rows(one),v)]

assert level(3,2,c,z3)==0
assert rows(F(2))==[a+2*t for a,t in zip(v,r)]
x,y=S.gens()[:2]


def cv(f,k):
    """Homogenize in (d,e) to degree k. Put d=2*(1+x*y), e=1, b=1/(4-4*x)."""
    def sub(z,m):
        assert z.degrees()[0]<=m
        size=z.degrees()[1]
        terms=((cc*(4-4*x)**(size-bb)*(2+2*x*y)**(m-ii)*h.n**hh*w.n**ww)
               for (ii,bb,hh,ww),cc in z.to_dict().items())
        return F(sum(terms,S.constant(0)),(4-4*x)**size)
    return sub(f.n,k)/sub(f.d,0)


vs=[cv(f,k) for f,k in zip(v,[4,4,5,5])]
rs=[cv(f,k) for f,k in zip(r,[1,1,2,2])]

alpha0=(rs[0]+2*rs[1])/(2*F(x))
v0=(vs[0]+2*vs[1])/(2*F(x))
de=alpha0.n.subs({'b':0})*(-rs[1].n.derivative(1))+alpha0.n.derivative(1)*rs[1].n.subs({'b':0})

cross=alpha0*vs[1]-rs[1]*v0
P0=cross.n//n.n
assert P0*n.n==cross.n and cross.d==36*(h.n+3*w.n-1)
A0=alpha0.n.subs({"b":0})
A1=alpha0.n.derivative(1)
B0=rs[1].n.subs({"b":0})
B1=rs[1].n.derivative(1)
zz=B1*v0.n-A1*vs[1].n
zy=-B0*v0.n+A0*vs[1].n


def reducez(i):
    # zz=324*de*z4/(p-1), zy=324*de*y*z4/(p-1)
    q=rs[i].n
    d0=q.subs({"b":0})
    d2=q.derivative(1).derivative(1)//2
    d1=q.derivative(1).subs({"b":0})
    a=vs[i]+F(d0*zz+(d1+y*d2)*zy,972*de)
    return a


P1,P2=[reducez(i) for i in [2,3]]

p=h.n+3*w.n
N=n.n
assert alpha0.d==rs[1].d==p-1 and v0.d==vs[1].d==324
assert rs[2].d==rs[3].d==3*(p-1)
assert vs[2].d==1215 and vs[3].d==4860
assert alpha0.n==(h.n-1)*y+4*h.n+6*w.n+2
assert rs[1].n==h.n+2-(2*p+1)*y
assert de==9*N*(N-1)
assert P1.d==2430*(N-1) and P2.d==4860*(N-1)
Ps=[P0,P1.n,P2.n//(h.n+1)]
assert Ps[2]*(h.n+1)==P2.n
assert [tuple(f.degrees()[:2]) for f in Ps]==[(3,5),(4,5),(4,5)]
assert [max(k+l for i,j,k,l in f.monoms()) for f in Ps]==[3,5,5]

if __name__=="__main__":
    print("Layer 2: all three boundary entries. Layer 3: normalized initial value.")
    print("Slopes in the free coefficient checked; parameter determinant",de)
    print("Degrees in x and y, degree in (h,w), number of terms")
    for f in Ps:
        print(tuple(f.degrees()[:2]),max(k+l for i,j,k,l in f.monoms()),len(f.coeffs()))
