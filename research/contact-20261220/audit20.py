"""Independent exact expansions of G329--332, with finite diagnostics."""
import sympy as S
from math import gcd
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def corner():
    b,k,h,hp,y=S.symbols("b k h hp y")
    p=4*b+1
    q=3*b+1
    a,ap,d,dp,c,e=S.symbols("a ap d dp c e")
    # Common powers of W removed. Vectors are (L derivative, W derivative).
    # One L in H_L is factored out separately.
    def grad(z,zp,s):
        return zp,s*z-b*k*zp
    def J(x,y):
        return x[0]*y[1]-x[1]*y[0]
    A=grad(a,ap,p)
    C=grad(d,dp,q)
    B=grad(c+e*k,e,b)
    H=(6,k)
    even=2*k*J(B,C)+(c+e*k)*J(H,C)+J(A,H)
    rhs=(6*b+1)*k*ap-6*p*a+c*(6*q*d-(8*b+1)*k*dp)+e*k*(8*q*d-(8*b+1)*k*dp)
    assert S.expand(even-rhs)==0
    z=p/q
    dex=q*d*hp/(b*h)
    test=even.subs({a:d*h,ap:z*dex*h,c:z,e:y*z,dp:dex})*b*h/(z*d*q)
    local=k*hp*((6*b+1)*h-(8*b+1)*(1+y*k))+b*h*(-6*h+6+8*y*k)
    assert S.cancel(test-local)==0
    assert S.expand(local.subs({h:1+y*k,hp:y}))==0
    t,r,w=S.symbols("t r w")
    variation=local.subs({h:1+y*k+r,hp:y})
    variation+=w*((6*b+1)*(1+y*k+r)-(8*b+1)*(1+y*k))
    assert S.expand(variation.subs({r:t,w:t*y,k:0})).coeff(t,1)==-2*b*y-6*b
    print("G330 normalized gradients, affine solution, first variation OK")
    z=S.Symbol("z")
    D=k+(2-z)*k**2/2+(2-z)*(3-2*z)*k**3/6
    a5=sum(S.prod(z-j for j in range(i))*S.expand(D**i).coeff(k,5)/S.factorial(i)
           for i in range(2,6))
    assert S.cancel(a5+z*(z-1)*(2-z)*(3-2*z)*(4-3*z)/120)==0
    print("G330 [k^5]",S.factor(a5))


def low():
    V5=[(i,j,k) for i,j,k in product(range(3),range(4),range(2))
        if i+2*j+4*k==5 and (not k or i==0)]
    assert V5==[(1,2,0)]
    assert max((4+1)+2,4+3)==7
    for q in range(2,300):
        for p in (2*q+1,2*q-2):
            if p<=q or gcd(p,q)!=1 or (p,q)==(4,3):
                continue
            den=p+q-1
            db=9*p//den-4
            dc=3*q//den
            assert db<=3 and dc<=1 and 9*q//den-4<0
    print("G329 layer 5 monomials",V5,"pole-order samples q=2..299")
    checks=0
    for i,j in product(range(1,35),repeat=2):
        exists=any(0<j*k-i*h<=i-k and gcd(k,h)==1
                   for k in range(2,i) for h in range(1,j))
        v=j%i
        assert exists==(v>=2 and (i,v)!=(4,2))
        if i+j-1 in (1,2,3,5):
            assert not exists
        if exists:
            a=j//i
            k=i//v+1
            h=a*k+1
            assert 1<=j*k-i*h<=i-k and gcd(k,h)==1
        checks+=1
    print("G331-332 arithmetic samples",checks)


def examples():
    T,Z=S.symbols("T Z")
    total=0
    for u,D,l in product(range(1,4),range(1,4),range(1,5)):
        k,h=(u+1)*D,u*D
        i,j=k+l,h+l
        b=S.Rational(u*i,(u+1)*j+k)
        X=Z**i+b*T**(-u-1)*Z**k
        Y=T*Z**j+T**(-u)*Z**h
        assert S.expand(X.diff(T)*Y.diff(Z)-X.diff(Z)*Y.diff(T)+i*Z**(i+j-1))==0
        assert X.subs(Z,0)==Y.subs(Z,0)==0
        total+=1
    print("G332 Laurent Jacobian samples",total)


if __name__=="__main__":
    corner()
    low()
    examples()
