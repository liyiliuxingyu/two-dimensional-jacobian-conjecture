"""Lift all outer roots separately in a synthetic normalized two-equation system."""
from math import gcd
import sympy as sp

def experiment(j,z):
    s=j+z
    mu=5*j-2
    t=2*z+1-j//2
    d=mu//4
    assert gcd(t,8*s)==8 and gcd(s,mu)==1 and s==t//2+d
    l=t//8
    k=l+d
    D=3*t//2-d
    p=next(1+i*t for i in range(2000,2200) if sp.isprime(1+i*t))
    root=pow(int(sp.primitive_root(p)),(p-1)//t,p)
    assert sp.n_order(root,p)==t
    q=d+2*l+1
    def inv(a):
        return pow(a,-1,p)
    def add(A,B):
        return [(x+y)%p for x,y in zip(A,B)]
    def scale(A,c):
        return [c*x%p for x in A]
    def mul(A,B):
        return [sum(A[i]*B[n-i] for i in range(n+1))%p for n in range(q)]
    def shift(A,d):
        return [0]*d+A[:q-d]
    def recip(A):
        B=[inv(A[0])]
        for n in range(1,q):
            B.append((-B[0]*sum(A[i]*B[n-i] for i in range(1,n+1)))%p)
        return B
    def power(A,m):
        B=[pow(A[0],m,p)]
        for n in range(1,q):
            B.append((inv(n*A[0])*sum(((m+1)*i-n)*A[i]*B[n-i] for i in range(1,n+1)))%p)
        return B
    one=[1]+[0]*(q-1)
    x=shift(one,1)
    def L(Y):
        return scale(add(scale(Y,3),scale(power(Y,3),-1)),inv(2))
    def eq(Z,Y):
        f=add(add(scale(power(Z,t),-3),power(Y,2)),scale(one,-1))
        g=add(add(L(Y),shift(power(add(Z,x),D),d)),scale(one,-1))
        return f,g
    traces=[]
    for i in range(t):
        w=pow(root,i,p)
        Z=scale(one,w)
        Y=scale(one,-2)
        for n in range(1,q):
            f,g=eq(Z,Y)
            Y[n]=2*inv(9)*g[n]%p
            Z[n]=(f[n]-4*Y[n])*w*inv(3*t)%p
        assert not any(sum(eq(Z,Y),[]))
        # Differentiate the two truncated identities with respect to p_act.
        Zy=scale(mul(mul(Y,Z),recip(add(power(Y,2),scale(one,-1)))),2*inv(t))
        Lp=scale(add(one,scale(power(Y,2),-1)),3*inv(2))
        V=shift(scale(power(add(Z,x),D-1),D),d)
        Yp=recip(add(Lp,mul(V,Zy)))
        Zp=mul(Zy,Yp)
        assert add(mul(Lp,Yp),mul(V,Zp))==one
        assert not any(add(scale(mul(power(Z,t-1),Zp),-3*t),scale(mul(Y,Yp),2)))
        W=add(Z,scale(x,-2))
        h=power(Z,k)
        hp=scale(mul(power(Z,k-1),Zp),k)
        A=power(W,l)
        Ap=scale(mul(power(W,l-1),Zp),l)
        assert h[d]==(-8*k*inv(27*t)*pow(w,13*l,p))%p
        assert (hp[d]*A[0]-h[d]*Ap[0])*27%p==(-h[d]*A[0])%p
        traces.append((h,hp,A,Ap))
    for j0 in range(8):
        for f,deg in enumerate((k,k,l,l)):
            for n in range(q):
                if (deg-n)%l:
                    assert sum(traces[i][f][n] for i in range(j0,t,8))%p==0
    nonzero=0
    for mask in range(256):
        if (mask>>4)==(mask&15):continue
        def S(f,n):
            return sum(traces[i][f][n] for i in range(t) if mask>>(i%8)&1)%p
        assert S(0,d)*S(2,0)%p!=0
        assert (S(1,d)*S(2,0)-S(0,d)*S(3,0))%p!=0
        nonzero+=1
    print("j,z,t,prime,orders,nonzero masks",j,z,t,p,q,nonzero)
for j,z in [(6,17),(14,39),(6,53)]:
    experiment(j,z)
