"""Compare the normalized recurrence with direct bivariate convolution over Q."""
from fractions import Fraction as Q
def jets(N,D,h,r=3,I=3,J=2):
    z={(0,0):1,(1,0):2,(2,0):1,(0,1):2,(1,1):2,(0,2):1}
    d={(0,0):h}
    for i in range(I+1):
        for j in range(J+1):
            if not(i+j):continue
            k=i*r+j*D
            L=1-2*N+k
            S=0
            for a in range(i+1):
                for b in range(j+1):
                    t=(a,b);u=(i-a,j-b)
                    S+=L*d.get(t,0)*d.get(u,0)+6*z.get(t,0)*d.get(u,0)+3*z.get(u,0)*z.get(t,0)
            d[i,j]=-S/(2*(h*L+3))
    return d

def check(t,D):
    q=3*t*t-1
    h=Q(1,2*t-1)
    e=Q(1,q)
    N=2*q+1
    L=(D+1)//2
    n=min(q-1,L)
    jets0=jets(N,D,h,2,n+3,1)
    f=lambda i,j:jets0[i,j]*(-1)**(i+j)/h
    g=[-f(i+3,0) for i in range(n+1)]
    x=[-f(i+2,1) for i in range(n+1)]
    C=g[0]*q**3
    assert C>0
    x=[u/(q*g[0]) for u in x]
    g=[u/g[0] for u in g]
    k=[None]+[(g[i]-g[i-1])*q for i in range(1,n+1)]
    v=[None]+[(x[i]-x[i-1])*q for i in range(1,n+1)]
    A=q*(-f(1,0)-2)
    B=q*q*(f(2,0)-1-A*e)
    Z=-f(0,1)-2
    M=q*(f(1,1)-2-Z)
    R=lambda j:Q(2*N-1-j)/(2*N-1-j-3/h)
    for j in range(2,n+1):
        gg=e*sum(g[i]*g[j-3-i] for i in range(j-2))
        gx=e*sum(g[i]*x[j-3-i] for i in range(j-2))
        u=R(2*j+6)*(A*k[j-1]-B*g[j-2]+C*gg/2)
        w=R(2*j+4+D)*(A*v[j-1]-B*x[j-2]+Z*k[j-1]-M*g[j-2]+C*gx)+2*k[j-1]
        assert k[j]-k[j-1]==e*u and v[j]-v[j-1]==e*w
        assert x[j-1]**2-x[j-2]*x[j]==e**2*(v[j-1]*v[j]-x[j-1]*w)
    assert n==L and x[n-1]**2>x[n-2]*x[n]
    return n-1

total=0
for t in [-7,-6,-4,4,6,7]:
    q=3*t*t-1
    ds=[7,15,2*((q-4)//2)+1]
    a=sum(check(t,D) for D in ds)
    total+=a
    print("T",t,"D",ds,"mixed steps",a)
    d=jets(2*q+1,7,Q(1,2*t-1),2,q+2,0)
    assert 0 < -d[q+2,0]/d[q+1,0] < 1
print("total",total,"exact steps and 6 terminal pure ratios")
