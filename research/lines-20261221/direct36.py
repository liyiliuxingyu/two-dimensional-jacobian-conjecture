"""Independent polynomial determinant via fraction-free elimination, G946."""
from weight36 import matrix, small, degree, shifts, certificate, DEG, BOUND
from flint import fmpz_poly as Poly

def bareiss(A):
    n=len(A)
    s=1
    last=Poly([1])
    for k in range(n-1):
        i=next(i for i in range(k,n) if A[i][k])
        if i!=k:
            s=-s
            A[k],A[i]=A[i],A[k]
        u=A[k][k]
        for i in range(k+1,n):
            v=A[i][k]
            for j in range(k+1,n):
                z=u*A[i][j]-v*A[k][j]
                q,r=divmod(z,last)
                assert not r
                A[i][j]=q
            A[i][k]=Poly()
        last=u
        if k%5==0:print("pivot index",k,"degree",u.degree(),flush=True)
    return s*A[-1][-1]

def shift(f,h):
    a=Poly()
    X=Poly([h,1])
    for t in reversed(f.coeffs()):
        a=a*X+t
    return a

def direct(T):
    n=len(T)
    A=[[r.get(j,Poly()) for j in range(n)] for r in T]
    D=bareiss(A)
    assert D.degree()==DEG
    print("exact degree",D.degree(),flush=True)
    assert [D(t) for t in range(2,8)]==small(T)
    for h in range(8,33):
        g=shift(D,h)
        if all(a>=0 for a in g.coeffs()) and g[0]>0:
            print("D(X+h) coefficientwise nonnegative with positive constant at h =",h)
            assert all(D(t)>0 for t in range(8,h))
            break
    V=shifts([D(t) for t in range(8,8+BOUND+1)])
    return certificate(V)

if __name__=="__main__":
    if not __debug__:raise SystemExit("enable assertions")
    direct(matrix())
