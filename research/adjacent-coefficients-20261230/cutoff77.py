"""Independent finite checks for G4809-G4826. No floating point."""
from flint import nmod_poly as Poly, nmod_mat as Mat, fmpq as Q, fmpq_poly as Rat
from math import comb, factorial, prod

def bottom(q,D,M):
    x=Rat([0,1])
    H=4*q+1
    for j in range(min(4,M//D)+1):
        # Work before removing (1-x)^4, and multiply out the proposed formula.
        direct=sum((-1)**a*comb(4-j,a)*Q(H,H-j*D-a)*x**(j*D+a)
                   for a in range(5-j))
        converted=sum((-1)**i*comb(4-j,i)*x**(j*D+i)*(1-x)**(4-i-j)*
                      Q(H*factorial(i),prod(H-j*D-a for a in range(i+1)))
                      for i in range(5-j))
        assert direct==converted

def ranks(q,b,D,M):
    p=65537
    N=2*q+1
    L=2*N-1
    assert (b*b+6*b==3*L and M<min(2*N-1,N+D) and L-M>abs(b))
    y=Poly([0,pow(q,-1,p)],p)
    z={0:y**0,1: -2*(y**0),2:y**0,D:-2*y,D+1:2*y,2*D:y*y}
    assert D>2 and len(z)==6
    zero=Poly([],p)
    F=[y**0]
    for k in range(1,M+1):
        F.append(zero)
        F[k]=(-(L-k)*sum((F[i]*F[k-i] for i in range(1,k)),zero)
               +2*b*sum((z[i]*F[k-i] for i in z if i<=k),zero)
               +(L-2*b)*sum((z[i]*z[k-i] for i in z if k-i in z),zero)
              )*pow(2*(L-k-b),-1,p)
        assert F[k].degree()<=k//D
    tau=2*(L-N-b)*pow(L-b,-1,p)*F[N]
    E=F[N:]
    E[0]=E[0]-tau
    out=[]
    for l in range(M-N+1):
        # Corrected tail equations.
        u=(2*(L-N-l)*sum((F[i]*E[l-i] for i in range(l+1)),zero)
            -2*b*sum((z[i]*E[l-i] for i in z if i<=l),zero)
            -tau*(F[l]+b*z.get(l,zero)))
        # Original equation with G of degree <N, evaluated independently.
        k=N+l
        v=((L-k)*sum((F[i]*F[k-i] for i in range(l+1,N)),zero)
           -2*b*sum((z[i]*F[k-i] for i in z if 0<=k-i<N),zero)
           -(L-2*b)*sum((z[i]*z[k-i] for i in z if k-i in z),zero)
           +tau*((L-2*l)*F[l]-b*z.get(l,zero)))
        assert u==-v
        out.append([int(u[i]) for i in range(M//D+1)])
    assert not any(out[0])
    return Mat(out,p).rank()

for t in [6,8,10]:
    q=3*t*t-1
    for D in [q-1,(q+1)//2,q//2,q//3,q//4]:
        M=2*q+D
        bottom(q,D,M)
        rr=[ranks(q,6*j-3,D,M) for j in [-t,t]]
        print(q,D,M,1+M//D,*rr)
        assert rr==[1+M//D]*2
print("independent tail and conjugation checks passed")
