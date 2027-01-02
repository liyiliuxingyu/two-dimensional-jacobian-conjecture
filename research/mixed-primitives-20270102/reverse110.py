"""Two rational charts. Exact series coefficients, weights and local Jacobians."""
from fractions import Fraction as R
import sympy as sy

def jac(f,g,x,y):
    return sy.cancel(f.diff(x)*g.diff(y)-f.diff(y)*g.diff(x))

def changes():
    X,s,c,d,z,q=sy.symbols("X s c d z q")
    assert jac(1+1/X,X**3*(s-c)-d*X**2,X,s)==-X
    for k in range(3,13):
        Z=-1+sum((2-i**2)*z**i for i in range(2,k))
        x=z**k*q+Z
        assert jac(x,1/z,z,q)==z**(k-2)
        assert sy.cancel((x-Z)/z**k-q)==0
        for m in (1,2,5):
            assert sy.cancel(z**(3*k*m)*(1/z)**((3*k-1)*m)*(1/z-c)**m-(1-c*z)**m)==0
    print("both Jacobians and leading coefficients checked")

def trunc(a,n):
    return (a+[R(0)]*(n+1))[:n+1]

def product(a,b,N):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(N+1)]

def reciprocal(a,N):
    b=[1/a[0]]
    for j in range(1,N+1):
        b.append(-sum(b[i]*a[j-i] for i in range(j))/a[0])
    return b

def inverse(k,r,b,y):
    # t=1/s and W=V(t)/t. Solve 1=bV + sum A_i t^(i+1)/V^i + Y t^(1-p) V^p.
    p=r-k+1
    V=trunc([1/b],k)
    def residual():
        iv=reciprocal(V,k)
        pw=trunc([R(1)],k)
        res=[b*v for v in V]
        res[0]-=1
        for i in range(0,1-p):
            A=y if i==-p else R(3+2*i)
            for j in range(1+i,k+1):
                res[j]+=A*pw[j-1-i]
            pw=product(pw,iv,k)
        return res
    for j in range(1,k+1):
        V[j]=-residual()[j]/b
    assert not any(residual())
    eng=reciprocal(V,k)
    pw=trunc([R(1)],k)
    for _ in range(r):
        pw=product(pw,eng,k)
    return [-u for u in reciprocal([R(1)]+[R(0)]*(r-1)+[-v for v in pw[:k+1-r]],k)]

def inverse_checks():
    count=0
    for k in range(3,10):
        for r in range(2,k):
            for b in [R(2,3),R(-5,2)]:
                a=inverse(k,r,b,R(0))
                assert a[0]==-1 and not any(a[1:r]) and a[r]==-b**r
                for y in [R(7,5),R(-3)]:
                    m=inverse(k,r,b,y)
                    assert a[:k]==m[:k]
                    assert m[k]-a[k]==-r*b**(k-1)*y
                    count+=1
    print("inverse paths checked with exact rational arithmetic",count)

def supports():
    count=ties=0
    for k in range(3,24):
        mu=3*k-1
        for a in range(8):
            u=k+a*mu
            n=1+3*a
            v=u-n
            assert mu*n==3*u-1
            for b in [u,v]:
                # For fixed i only the smallest allowed j can maximize k*i-j.
                top=[]
                for i in range(3*b+1):
                    j=max(0,(u*i-b+n-1)//n)
                    assert u*i-n*j<=b and (not j or u*i-n*(j-1)>b)
                    assert k*i-j<=b
                    if k*i-j==b:top.append(i)
                    if a:
                        assert k*i-j<=k-(b==v)+(a*(i-1))//n or i==0
                    count+=1
                assert top==([3*b] if a else list(range(1,3*b+1)))
                ties+=len(top)
            for L in range(2,k):
                assert n*L<u
    print("maximum z heights on columns and all ties",count,ties)

def edge():
    n,u,T=sy.symbols("n u T")
    f,g,F,G=sy.symbols("f g F G")
    a=sy.expand((f+n*T*F)*(g+u*T*G)-u*T*F*(g+n*T*G))
    assert sy.expand(a-f*g-u*T*f*G+(u-n)*T*F*g)==0
    t=sy.symbols("t")
    for k in range(3,17):
        assert sy.binomial(R(1,3),k)-sy.binomial(R(-2,3),k)==sy.binomial(R(-2,3),k-1)
    print("edge equation and binomial difference checked")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    changes()
    inverse_checks()
    supports()
    edge()
