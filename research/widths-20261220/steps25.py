"""G488--489. Fixed ordinary linear solves without rational-function RREF."""
from sympy import Matrix, zeros, expand
from pencil25 import x,y,T,pencil,deriv
from sympy.polys.matrices import DomainMatrix

def exact_rank(A):
    return DomainMatrix.from_Matrix(A).to_field().rank()

def trajectory(A,B,w):
    assert exact_rank(A)==A.cols
    basis=[]
    sols=[]
    while True:
        if w.is_zero_matrix:
            return "zero",basis,sols
        if basis:
            K=Matrix.hstack(*basis)
            if exact_rank(K.row_join(w))==len(basis):
                return "dependent",basis,sols
        R,piv=DomainMatrix.from_Matrix(A.row_join(w)).to_field().rref()
        if len(piv)!=A.cols:
            return "stopped",basis,sols
        basis.append(w)
        sol=R.to_Matrix()[:A.cols,A.cols]
        assert A*sol==w
        sols.append(sol)
        w=-B*sol

def run(U,s,expected):
    U=expand(U)
    cols,eq=pencil(U)
    n=U.as_poly(x,y).total_degree()
    A=Matrix(eq[:,:-1].subs(T,s))
    B=Matrix(eq[:,:-1].diff(T))
    H=(n-1)**2+1
    radius=(n-1)*(H-1)-(n-1)*(n-2)//2
    assert exact_rank(B)==radius
    kind,vecs,sols=trajectory(A,B,Matrix(eq[:,-1]))
    assert kind==expected
    assert len(vecs)<=radius
    if kind=="zero":
        v=expand(sum((U-s)**i*sum(f*m for f,m in zip(sol,cols))
                     for i,sol in enumerate(sols)))
        assert deriv(U,v)==1
        a=v.as_poly(x,y)
        assert a.total_degree()==a.degree(y)
        assert a.degree(y)//n+1==len(sols) and a.degree(y)%n!=0
    print((n,s),"rank(L1)",radius,kind,"independent solved vectors",len(sols))

if __name__=="__main__":
    X=x+y
    for s in (1,2):
        run(x+y**2,s,"zero")
        run(y+(x+y**2)**2,s,"zero")
        run(X+X**2*y,s,"dependent")
        run(X+X**3*y,s,"dependent")
        run(X+(X*y)**2,s,"stopped")
    # Non-geometric matrices: check the zero test for all lengths through 12.
    for n in range(1,13):
        A=zeros(n)
        for i in range(n-1):
            A[i+1,i]=1
        kind,vecs,sols=trajectory(Matrix.eye(n),-A,Matrix.eye(n)[:,0])
        assert kind=="zero" and len(sols)==n
    print("Synthetic chain lengths 1 through 12 passed.")
