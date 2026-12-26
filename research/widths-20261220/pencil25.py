"""G485--487. Exact linear pencil for a fixed first coordinate over Q."""
from sympy import (symbols, Poly, QQ, ImmutableSparseMatrix, Matrix, expand,
                   diff, cancel, fraction, rem, factor)
from sympy.polys.matrices import DomainMatrix

x,y,T=symbols("x y T")

def deriv(U,V):
    return expand(diff(U,x)*diff(V,y)-diff(U,y)*diff(V,x))

def pencil(U):
    U=expand(U)
    n=Poly(U,x,y).total_degree()
    assert n>=2 and U.coeff(y,n)==1
    H=(n-1)**2+1
    cols=[x**i*y**j for j in range(n) for i in range(H+1-j) if i+j>0]
    rows=[(i,j) for j in range(n) for i in range(H+n-1-j)]
    k=len(cols)
    ind={r:i for i,r in enumerate(rows)}
    eq=Poly(U-T,y,domain=QQ[x,T])
    data={(ind[(0,0)],k):1}
    for j,m in enumerate(cols):
        a=Poly(deriv(U,m),y,domain=QQ[x,T]).rem(eq).as_expr()
        for ij,v in Poly(a,x,y).terms():
            assert Poly(v,T).degree()<=1
            if v:
                data[ind[ij],j]=v
    return cols,ImmutableSparseMatrix(len(rows),k+1,data)

def test(U,expected,check_zero=False):
    U=expand(U)
    cols,A=pencil(U)
    n=Poly(U,x,y).total_degree()
    k=len(cols)
    B=DomainMatrix.from_Matrix(A).to_field()
    R,piv=B.rref()
    assert list(piv[:k])==list(range(k))
    if check_zero:
        L=A.subs(T,0)
        assert L[:,:k].rank()==L.rank()<k
    if len(piv)>k:
        assert expected==0
        print(n,k,U,"no rational solution")
        return
    q=R.to_Matrix()[:k,k]
    f=Poly(1,T,domain=QQ)
    for v in q:
        f=f.lcm(Poly(fraction(cancel(v))[1],T,domain=QQ))
    f=f.monic().as_expr()
    assert f==expected
    coeffs=[cancel(v*f) for v in q]
    assert all(Poly(v,T,domain=QQ).degree()<k for v in coeffs)
    assert all(expand(v)==0 for v in A*Matrix(coeffs+[-f]))
    V=expand(sum(v.subs(T,U)*m for v,m in zip(coeffs,cols)))
    assert deriv(U,V)==expand(f.subs(T,U))
    print(n,k,U,"ideal generator",f,"solution",factor(V))

if __name__=="__main__":
    X=x+y
    for U in [x+y**2,x+y**3,y+(x+y**2)**2]:
        test(U,1)
    for a in (2,3):
        test(X+X**a*y,T**(a-1),True)
    test(X+(X*y)**2,0)
    U=x+x**2*y
    assert deriv(U,1+x*y)==U
    assert rem(deriv(U,y*(1+2*x*y))-1,U,x,y)==0
    print("Zero fiber check passed.")
