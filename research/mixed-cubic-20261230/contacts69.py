"""Local checks for the gradient length, the resonance term and tangent changes."""
from fractions import Fraction as Q
from math import comb, factorial, prod
from sympy import symbols, diff, expand, cancel, Matrix, Poly

def local():
    count=sing=0
    for m in range(1,33):
        for k in range(2,41):
            d,r=divmod(m*(k-1),k)
            if r==0:
                assert m%k==0 and 0<=d<=m and comb(m,d)>0
                continue
            v=sum(Q((-1)**(m-j)*comb(m,j),m*(k-1)-j*k) for j in range(m+1))
            t=Q(factorial(m)*k**m,prod(m*(k-1)-j*k for j in range(m+1)))
            assert v==t and v
            count+=1
            if m>=2 and k%m==0:
                e=k//m
                assert e>=2 and m*(k-1)==m*(m*e-1)
                assert (m*e-1)%e==e-1
                sing+=1
    print("Nonresonant leading sums",count,"cover cases",sing)


def lengths():
    W,z=symbols("W z")
    count=0
    for q in (3,5,7,9):
        for C in (W**q,W**q+W**2,W**q+W**3+W):
            for beta in [0,1]:
                V=W*z**2-beta*z-C
                A=Poly(diff(V,W),z,W)
                B=Poly(diff(V,z),z,W)
                from sympy import groebner
                gb=groebner([A.as_expr(),B.as_expr()],z,W,order="lex",domain="QQ")
                lt=[g.LM(order="lex").exponents for g in gb.polys]
                assert any(i==0 and j<=q+1 for i,j in lt)
                assert any(j==0 and i<=q+1 for i,j in lt)
                size=sum(not any(a<=i and b<=j for a,b in lt)
                         for i in range(q+1) for j in range(q+1))
                assert size==q+1
                count+=1
    print("Gradient quotient dimensions by Groebner bases",count)


def changes():
    u,s,z,t,c,B,r,d,p,A=symbols("u s z t c B r d p A")
    # The first- and second-order terms about a moving double root.
    W=(c+z)*u**2+B*u
    R=r+d*W
    delta=expand(-2*(c+z)*u*R-B*(R-r)+W*R**2)
    L=-2*c*r+B*r**2-B**2*d
    def linear(f):
        y=expand(f.subs({u:t*u,z:t*z,s:t*s}))
        return y.coeff(t,1)
    assert expand(linear(delta)-L*u)==0
    ds=cancel(A*((z+delta)**2-z**2)/u)
    assert expand(linear((1-u*R)*(s+ds))-s-A*(2*L*z+L**2*u))==0
    assert expand(
        cancel(A*((z+p*s)**2-z**2)/s)-A*(2*p*z+p**2*s))==0
    M=Matrix([[1,p],[0,1]])
    N=Matrix([[1,0],[A*L,1]])
    assert (M*N).det().expand()==1
    print("Both linear changes and their determinant checked")


if __name__=="__main__":
    local()
    lengths()
    changes()
