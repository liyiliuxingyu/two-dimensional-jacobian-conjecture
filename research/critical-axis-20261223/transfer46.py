"""Independent finite Taylor lifts in z for the three different primes.
No Laurent support bound, asymptotic approximation or large-binomial valuation
is used by the computation of the coefficient.
"""
from flint import nmod_poly as P
from math import comb

def unit(x,p):
    v=0
    assert x>0
    while x%p==0:
        x//=p
        v+=1
    return v,x

def surface(p,r,d,alpha,n,a):
    mod=p**a
    z=P([0,1],mod)
    w=1+alpha*z
    den=1+(d+1)*alpha*z
    mult=n+1
    b=2*r-1
    if p==2:
        B=z+z*z
        exp=3
        off=[(j%2,0) for j in range(p)]
    elif p==3:
        B=z
        exp=2*b+1
        off=[((2*r-3)*j*(j-1),0) for j in range(p)]
    else:
        assert p==5
        B=z+3*z*z if r==1 else 2*z
        exp=4 if r==1 else 7
        off=([(4,4),(1,0),(1,2),(4,0),(0,4)] if r==1
             else [(0,0)]*4+[(-1,0)])
    s=z*w**d
    def product(A,B):
        return A.mul_low(B,mult)
    trans=product(r*w,den.inverse_series_trunc(mult))
    scale=(w**exp).inverse_series_trunc(mult)
    def T(Y):
        return product(trans,z*Y.derivative())
    def rem(B):
        g=1-T(B)
        dg=T(g)
        y=s
        for j in range(b):
            y=product(g,T(y))-(2*j+1)*product(y,dg)
        lhs=product(B,g.pow_trunc(2*b+1,mult))+(2*r-3)*y
        return product(scale,lhs)
    for j in range(1,a):
        terms=list(map(int,rem(B).coeffs()))
        terms.extend([0]*(mult-len(terms)))
        # Solve the triangular system in z. Column i has diagonal 1
        # and possible nonzero entries only in rows i+1 and i+2.
        v=p**j
        assert all(x%v==0 for x in terms)
        t=[(-x//v)%p for x in terms]+[0,0]
        for i in range(mult):
            b1,b2=off[i%p]
            t[i+1]=(t[i+1]-t[i]*b1)%p
            t[i+2]=(t[i+2]-t[i]*b2)%p
        B+=v*P(t[:mult],mod)
    assert rem(B).is_zero()
    # [z^n] B*(1+(d+1)*alpha*z)*(1+alpha*z)^(-dn-1).
    A=list(map(int,product(B,den).coeffs()))
    A.extend([0]*(mult-len(A)))
    order=0
    fac=1
    ans=A[n]
    for i in range(1,mult):
        v,x=unit(d*n+i,p)
        w0,y=unit(i,p)
        order+=v-w0
        assert order>=0
        fac=(-alpha*fac*x*pow(y,-1,mod))%mod
        ans=(ans+A[n-i]*fac*pow(p,order,mod))%mod
    return ans

def run(p,r,m,e,u):
    d,alpha={2:(4,1),3:(3*r,2*r-3),5:(5,3-r)}[p]
    q=(2//r if p!=2 else 1)
    j=unit(comb((d+1)*q*m-1,q*m-1),p)[0]
    k=e-u+j
    assert e-u>={2:3,3:2,5:2}[p]
    assert p**u>={2:10,3:70,5:200}[p]*k
    n=q*m*p**e-p**u+1
    ans=surface(p,r,d,alpha,n,k+1)
    assert ans and unit(ans,p)[0]==k
    print("p r m e u n k residue",p,r,m,e,u,n,k,ans,flush=True)

if __name__=="__main__":
    for m in (1,5,7):
        run(2,1,m,11,7)
    for r in (1,2):
        run(3,r,1,7,5)
        run(3,r,4,8,6)
        run(5,r,1,6,4)
        run(5,r,2,6,4)
