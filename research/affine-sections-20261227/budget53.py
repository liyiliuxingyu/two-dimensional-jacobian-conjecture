"""Check both forms of the projection formula, with u,v,V independent."""
from itertools import product
from sympy import symbols, cancel

N,n,r,m=symbols("N n r m",positive=True)
u,v,V,U,z,Z=symbols("u v V u1 v1 V1")
R=N*r+1


def symbolic(sig):
    k=N/sig
    b=(N*n+1)*R
    L=k*u+v
    L1=k*U+z
    W=V+sig*r*v
    W1=Z+sig*r*z
    surface=(R*W**2-N*r*(W-u)**2-(m*r+1)*V**2)/r-W+u+(m-1)*V-(sig-1)*(u+(b+1)*v)
    plane=sig*L*(L-1)-R*u*(k*u-1)
    cross=(R*W*W1-N*r*(W-u)*(W1-U)-(m*r+1)*V*Z)/r
    lower=sig*(sig*r-1)*L*(L-1)+V*(2*sig*L+m-2-m*V)
    lower-=(sig-1)*(R*(N*n*v+u*(u-1))+2*L)
    pair=sig*(sig*r-1)*L*L1+sig*(L*Z+L1*V)-m*V*Z-(sig-1)*R*u*U
    assert cancel(surface-plane-lower)==0
    assert cancel(cross-sig*L*L1+R*k*u*U-pair)==0
    assert cancel(lower.subs({u:u+U,v:v+z,V:V+Z})-lower-
                  lower.subs({u:U,v:z,V:Z})-2*pair)==0
    print("symbolic surface, plane, polarization, pair OK for sigma",sig)


def finite(N,n,r,m,sig):
    k=N//sig
    cnt=0
    for u,v in product(range(6),range(1,14)):
        L=k*u+v
        R=N*r+1
        if R*u>sig*L or (sig==N and (L<=r or u>n*(N-1))):
            continue
        growth=sig*L*(L-1)-R*u*(k*u-1)
        # Each of the k*u near sheets has gap R/k with every other near sheet.
        assert k*growth==k*sig*v*(v-1+2*k*u)+(k*u)*(k*u-1)*(N-R)
        for V in range(sig*L+1):
            lo=sig*(sig*r-1)*L*(L-1)+V*(2*sig*L+m-2-m*V)
            lo-=(sig-1)*(R*(N*n*v+u*(u-1))+2*L)
            if sig==1:
                assert lo>=(r-m+1)*L*(L-1)
            else:
                d=N-m
                c=(n*(N+d-1)*N*N+N)*r+(N-1)*(N*(m-2)+N*n+2)
                assert r*lo>=(N*N*r*r-c)*L*(L-1)
            cnt+=1
    return cnt


if __name__=="__main__":
    symbolic(1)
    symbolic(N)
    for axis in (True,False):
        count=0
        for a,d,r0 in product(range(1,6),range(1,5),range(1,13)):
            N0=d*(a+1)+2
            count+=finite(N0,a,r0,N0-d,1 if axis else N0)
        print("integer tests",("axis" if axis else "branch"),count)
    print("The integer data only test identities and inequalities.")
