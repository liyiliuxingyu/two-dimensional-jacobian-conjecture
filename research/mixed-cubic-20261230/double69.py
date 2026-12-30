"""Mixed model a=2, ell=1. Retain the quadratic coefficient of the Newton edge."""
from pathlib import Path
import sys
from sympy.polys.fields import field
from math import comb
import sympy as sp
from functools import cache
K,h,b,c = field("h,b,c",sp.QQ)
w=2*h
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

P=6*b**2*(4*b-1)*(J(2,3)-choose(w,2)*T/b**2)
Lam=-3*b*H
v=n/3
A=-3*(n-2)*J(2,2)
B=(v-1)*A**2/(2*v*Lam)
def forms(x,y):
    D=-3*(n-3)*J(3,3,x,y)-(w-1)*A/b
    T8=(w-2)*D/b+choose(w-1,2)*A/b**2
    T10=(w-2)*B/b+(h-1)*A*D/(h*Lam)
    return [
        J(3,4,x,y)-choose(w,3)*T/b**3,
        J(4,5,x,y)-choose(w,4)*T/b**4+B/(3*(n-5)),
        3*(n-4)*J(4,4,x,y)+T8-(3*(n-5)-(3*alpha-8))*B/(3*(n-5)),
        J(5,6,x,y)-choose(w,5)*T/b**5+T10/(3*(n-6))]
vals=forms(zero,zero)
rs=[u-v for u,v in zip(forms(one,zero),vals)]
ss=[u-v for u,v in zip(forms(zero,one),vals)]
def minor(i,j,k):
    return vals[i]*(rs[j]*ss[k]-ss[j]*rs[k])-rs[i]*(vals[j]*ss[k]-ss[j]*vals[k])+ss[i]*(vals[j]*rs[k]-rs[j]*vals[k])


def reduce_rows():
    U,V,H=sp.symbols("b c h")
    p=sp.Poly(P.numer.as_expr(),V,U,H,domain=sp.ZZ)
    assert P.denom==K.ring.one
    assert p.degree(V)==2
    pair=[]
    for i,div in [(2,U**10*(4*U-1)**9*H**2*(H+1)**2),
                  (3,U**12*(4*U-1)**6*H**2)]:
        f=minor(0,1,i)
        assert f
        q=sp.Poly(f.numer.as_expr(),V,U,H,domain=sp.ZZ)
        res=p.resultant(q).as_expr()
        q2=sp.Poly(sp.cancel(res/div),U,H,domain=sp.ZZ)
        print("Minor",i,"terms",len(q.terms()),"reduced resultant degrees",q2.degree_list())
        pair.append(q2)
    assert [q.degree_list() for q in pair]==[(11,19),(18,24)]
    return pair


def evaluate(poly,h0):
    coeffs=poly.eval(1,h0).all_coeffs()
    coeffs=[int(c) for c in coeffs]
    return [0]*(poly.degree()+1-len(coeffs))+coeffs


def det(pair,h0):
    from bareiss68 import determinant
    mat=[]
    for poly in pair:
        coeffs=evaluate(poly,h0)
        count=30-len(coeffs)
        for j in range(count):
            mat.append([0]*j+coeffs+[0]*(count-j-1))
    assert len(mat)==29 and all(len(row)==29 for row in mat)
    return determinant(mat)


def small():
    def coeff(r,i):
        return sum(sp.binomial(r,i-j)*sp.binomial(i-j,j)*U**j for j in range(i//2+1))
    U,V,H=sp.symbols("b c h")
    q=sp.Rational(5,3)
    X=sp.expand(coeff(sp.Rational(7,3),6))
    Z=sp.expand(coeff(q,6)*(2*U*V-1)-coeff(q,5)*((1-4*U)/3-U*V+2*U))
    Y=sp.resultant(Z,P.numer.as_expr().subs(H,1),V)
    assert sp.gcd(X,Y)==1
    print("h=1: exact gcd of the two b polynomials is 1")


def main():
    from bareiss68 import first_differences
    small()
    pair=reduce_rows()
    value=det(pair,4)
    assert value!=0
    print("h=4 determinant sign",1 if value>0 else -1)
    bound=18*19+11*24
    assert bound==606
    samples=[-det(pair,i+7) for i in range(bound+1)]
    diff=list(first_differences(samples))
    assert min(diff[:583])>0 and diff[583:]==[0]*24
    print("Negative determinant at h=7+k: differences 0..582 positive, 583..606 zero")
    # The following residue documents the value without a long integer transcript.
    print("First value modulo 1000000007",samples[0]%1000000007)


if __name__=="__main__":
    base=Path(__file__).resolve().parent.parent if __file__!="<stdin>" else Path("research")
    sys.path.insert(0,str(base/"punctured-chart-20261230"))
    main()
