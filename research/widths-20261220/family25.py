"""G478--479. Exact construction of a local polynomial germ for each k>=2."""
from math import gcd
from sympy import (Integer, Matrix, diag, symbols, prod, factor, cancel,
                   Poly, expand, binomial, diff)

u,t,k=symbols("u t k")
columns=((0,0),(1,0),(2,0),(3,0),(3,1),(4,0),(5,0),(5,1))

def remainder(s,l,N):
    return prod((2*s-2*v-1)*N/(2*(l+v*N+1)) for v in range(s))

def matrix(k,cols=columns):
    g=2*k-1
    N=5*k-2
    A=Matrix.zeros(len(cols),len(cols))
    for col,(j,eps) in enumerate(cols):
        for h in range(eps,6,2):
            s=(h+eps)//2
            l=(5-h)*g+j*k-eps*(k+g)
            row=j+s-eps
            assert expand(l+s*N-(5*g+row*k))==0
            A[row,col]+=factor(binomial(5,h)*remainder(s,l,N))
    return A

def verify_matrix():
    N=5*k-2
    A=matrix(k)
    assert A[0,0]==1 and A[1,1]==1 and A[2,2]==1
    assert all(A[i,j]==0 for i in range(3) for j in range(i+1,8))
    B=diag(4*(4*k-1),8*k*(9*k-2),32*k*(5*k-1),
           8*k*(11*k-2),224*k*(k+1)*(6*k-1))*A[3:,3:]
    expected=Matrix([
        [4*(4*k-1),5*N,0,0,0],
        [40*k*N,15*N**2,8*k*(9*k-2),0,0],
        [12*N**2,3*N**3,80*k*N,32*k*(5*k-1),40*k*N],
        [0,0,5*N**2,40*k*N,10*N**2],
        [0,0,0,60*(k+1)*N**2,15*N**3]])
    assert all(cancel(x)==0 for x in B-expected)
    d=factor(expected.det(method="domain-ge"))
    assert expand(d-19200*k*(2*k-3)*N**7*(54*k-47))==0
    print("symbolic row-scaled determinant",d)
    short=columns[:6]+((4,1),)
    bad=matrix(Integer(3),short)
    assert bad[1:,1:].rank()<bad[1:,:].rank()
    print("short system at k=3",bad[1:,1:].rank(),bad[1:,:].rank())
    G=symbols("G")
    coeff=sum((-1)**j*binomial(5,j)/(2*(j*G+1)) for j in range(6))
    assert cancel(coeff-60*G**5/prod(j*G+1 for j in range(1,6)))==0
    print("second characteristic coefficient",factor(coeff))

def build(index):
    if type(index)!=int or index<2:
        raise ValueError("index must be an integer >=2")
    k=Integer(index)
    g=2*k-1
    N=5*k-2
    A=matrix(k)
    sol=A.inv()[:,0]
    W=expand(sum(sol[j]*u**eps*t**(l*k-eps*(k+g))
                 for j,(l,eps) in enumerate(columns)))
    assert W.subs({u:0,t:0})==1
    W5=expand((u+t**g)**5*W)
    U=u**2+t**N
    V=0
    residual=0
    for (i,l),a in Poly(W5,u,t).terms():
        while i>0:
            c=a/(2*(l+1))
            V+=c*u**(i-1)*t**(l+1)
            a=c*(i-1)*N
            i,l=i-2,l+N
        residual+=a*t**l
    assert expand(residual)==t**(5*g)
    V=expand(V-u*t**N/N-2*u**3/(3*N))
    assert expand(diff(U,u)*diff(V,t)-diff(U,t)*diff(V,u)-W5)==0
    axis=Poly(V.subs(u,-t**g),t)
    # Subtract the three coefficients of 2/(3N) U^(3/2) through 4g+1.
    R=axis.as_expr()-2*t**(3*g)/(3*N)*(1+3*t**k/2+3*t**(2*k)/8)
    low=Poly(R,t).terms()[-1]
    assert low[0]==(4*g+1,)
    assert low[1]==60*g**5/prod(j*g+1 for j in range(1,6))
    assert gcd(2*g,3*g,4*g+1)==1
    return U,V,W,(2*g,3*g,4*g+1),low[1]

if __name__=="__main__":
    verify_matrix()
    for index in (2,3,4,5,7,9,16,31):
        U,V,W,seq,c=build(index)
        print("k",index,"sequence",seq,"terms in V",len(Poly(V,u,t).terms()),"coefficient",c)
    print("Exact local Jacobians only; these are not Keller maps.")
