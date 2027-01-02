"""Check the balanced leading equation by solving from the highest power of u."""
from fractions import Fraction as Q
from math import comb, factorial


def rising(a,k):
    v=Q(1)
    for j in range(k):v*=a+j
    return v


def obstruction(nu,m):
    # The remaining constant term after fitting u^m down to u^1, symbolically in c.
    D=(m-1)*nu+1
    p=[[Q(0)]*(m+1) for i in range(m+2)]
    for k in range(m,0,-1):
        for j in range(m+1):
            v=(-1)**j*comb(m,k) if j==m-k else 0
            p[k-1][j]=(v+2*nu*(k+1)*p[k+1][j])/(2*(D-nu*(k-1)))
    remainder=[2*nu*a for a in p[1]]
    remainder[m]+=(-1)**m
    return remainder


def direct(nu,m):
    r,e=divmod(m,2)
    a=Q(e,2)+Q(1,2*nu)
    b=Q(1+e,2)-Q(1,2*nu)
    assert b>=a>0
    ob=obstruction(nu,m)
    assert ob[e] and not any(ob[1-e::2])
    h=[Q(comb(r,j))*rising(a,j)/rising(a+b,j) for j in range(r+1)]
    assert ob[e::2]==[ob[e]*x for x in h]
    # Coefficients in z=1+c^2, including the normalization.
    t=[sum(h[k]*comb(k,j)*(-1)**(k-j) for k in range(j,r+1)) for j in range(r+1)]
    checked=[comb(r,j)*rising(a,j)*rising(b,r-j)/rising(a+b,r) for j in range(r+1)]
    assert t==checked and min(t)>0
    assert all(t[i+1]*(i+1)*(b+r-i-1)==t[i]*(r-i)*(a+i) for i in range(r))
    return [v*rising(a+b,r)/factorial(r) for v in t]


def check(nu,e,N):
    a=Q(e,2)+Q(1,2*nu)
    b=Q(1+e,2)-Q(1,2*nu)
    F=[[Q(1)]]
    if e:assert direct(nu,1)==F[0]
    for n in range(1,N+1):
        F.append(direct(nu,2*n+e))
        row=[Q(0)]*(n+1)
        k=n-1
        for j,v in enumerate(F[k]):
            row[j]+=(k+b)*v
            row[j+1]+=(k+a)*v
        if k:
            for j,v in enumerate(F[k-1]):row[j+1]-=(k+a+b-1)*v
        assert row==[n*x for x in F[n]]
    return N+e


if __name__=="__main__":
    count=sum(check(nu,e,12) for nu in range(2,15) for e in range(2))
    print("Balanced polynomials checked",count)
    for m in range(1,8):
        v=obstruction(3,m)
        print("nu=3, m="+str(m),"normalized in c^2",*[str(a/v[m%2]) for a in v[m%2::2]])
