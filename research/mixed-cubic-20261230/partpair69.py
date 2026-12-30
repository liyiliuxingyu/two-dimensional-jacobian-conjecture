"""Separate the even and odd layers when a=1 and D(f)=f. No sample roots."""
from sympy.polys.fields import field
from math import comb
import sympy as sp
from functools import cache
K,h,b,c = field("h,b,c",sp.QQ)
w=h
n=2*w+h+1
alpha=w+h/3
H=1-4*b
T=H/(2*alpha-n+1)
one,zero=K.one,K.zero
beta=alpha-K(2)/3

@cache
def coeff(row,j,k):
    if j==0 and k==0:
        return b if not row else w*H/n-b*c+2*b
    if j==0 and k==1:
        return -2*b if not row else 2*b*c-1
    q=(alpha-1 if row==0 else beta)-j+1
    if k>=2:
        z=n+2-k
        return (z*coeff(row,j,k-2)-(q-z)*coeff(row,j,k-1))/(b*(2*q-z))
    r=n*coeff(row,j-1,0)
    s=(2*q-n+1)*coeff(row,j-1,1)
    u=(2*b*s-r)/(4*b-1)
    v=(2*r-s)/(4*b-1)
    return u/q if k==1 else coeff(row,j-1,0)-(u+b*v)/q

def choose(x,j):
    p=one
    for i in range(j):
        p=p*(x-i)/(i+1)
    return p

def J(i,k,z6=zero,z8=zero):
    total=zero
    for j,p,r,a in [(0,1/alpha,0,-1),(1,one,1,0),(3,z6,0,1),(4,z8,1,2)]:
        if i<j or not p:continue
        q=i-j
        total+=p*choose(alpha-K(2*j)/3,q)*sum(comb(q,s)*(c**(q-s) if q>s else one)*coeff(r,a+q,k+s) for s in range(q+1))
    return total

def factor(y):
    return sp.factor(y.numer.as_expr()),sp.factor(y.denom.as_expr())

P=6*b**2*(4*b-1)*(J(2,3)-choose(w,2)*T/b**2)
X=J(3,4)-choose(w,3)*T/b**3
Y=J(3,3)-(n-2)*(w-1)*J(2,2)/(b*(n-3))
W=X*coeff(0,1,3)-Y*coeff(0,1,4)

def substitute(R):
    # h=y+l, y=(v+2)(3l-2)-1, l=x+3. Work with two sparse variables.
    H,Y=sp.symbols("h y")
    from sympy.polys.rings import ring
    S,x,v=ring("x,v",sp.ZZ)
    l=x+3
    t=(v+2)*(3*l-2)-1
    R1=sp.Poly(R,H,Y,domain=sp.ZZ)
    # Translate h by y first, then group by degree in y.
    data={}
    for (i,j),a in R1.terms():
        for r in range(i+1):
            ypow=i+j-r
            if ypow not in data:
                data[ypow]=S.zero
            data[ypow]+=int(a)*comb(i,r)*l**r
    poly=S.zero
    for k in range(max(data),-1,-1):
        poly=poly*t+data.get(k,S.zero)
    return poly


def main():
    H,Y,U,V,B,C=sp.symbols("h y w z b c")
    assert P.denom == K.ring.one
    den=6*b**3*(4*b-1)**2*(h+2*w-2)*(h+3*w-3)
    W1=W*den
    assert W1.denom==K.ring.one
    P1=P.numer.as_expr()
    W1=W1.numer.as_expr()
    D=sp.factor(sp.resultant(P1,W1,C))
    # The fourth-layer polynomial with independent w is restated here.
    Ph=12*B**3*C**2*H + 24*B**3*C**2*U - B**2*C**2*H + B**2*C**2 - 24*B**2*C*H - 24*B**2*C*U - 12*B**2*C - 36*B**2*H + 4*B*C*H + 2*B*C + 27*B*H + 6*B*U + 9*B - 4*H - 2
    assert sp.expand(Ph.subs(U,H)-P1)==0
    P2=Ph.subs({H:Y,U:Y+1})
    A=sp.resultant(P1,P2,C)
    A=sp.cancel(A/(B**4*(4*B-1)**2))
    D=sp.cancel(D/(B**6*(4*B-1)**4*H**2))
    for e,i in [(A,4),(D,5)]:
        assert sp.Poly(e,H,Y,B,domain=sp.ZZ).degree(B)==i
    R=sp.resultant(A,D,B)
    R1=sp.Poly(R,H,Y,domain=sp.ZZ)
    print("Resultant degrees",R1.degree(H),R1.degree(Y),R1.total_degree())
    p=substitute(R)
    assert p.get((0,0),0)!=0 and (min(p.values())>0 or max(p.values())<0)
    print("Shifted degrees",p.degree(0),p.degree(1),"same-sign terms",len(p))
    print("Value at l=3, v=2",p[(0,0)])


if __name__ == "__main__":
    main()
