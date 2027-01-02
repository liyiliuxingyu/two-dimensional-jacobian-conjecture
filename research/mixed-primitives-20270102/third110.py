"""Third affine chart: exact low jets, Jacobian, chart descent and degree checks."""
import sympy as sy

def jac(f,g,x,y):
    return sy.cancel(f.diff(x)*g.diff(y)-f.diff(y)*g.diff(x))

def inverse():
    z,q,A,B,c,P,t=sy.symbols("z q A B c P t")
    W=(1-c*z)*q+A
    Q=q*W+B
    p=q*Q
    assert sy.expand(W*p-Q*(Q-B))==0
    assert jac(p,1/q,z,q)==c*q
    zz=(1+A*t+B*t**2-P*t**3)/c
    assert sy.cancel(p.subs({q:1/t,z:zz})-P)==0
    assert jac(zz,1/t,P,t)==t/c
    print("inverse and two determinant formulas verified")

def jets():
    h,y=sy.symbols("h y")
    c,d,Z,Y=sy.symbols("c d Z Y",nonzero=True)
    for k in range(3,13):
        # Model Z_0(s) by its value and derivative at c.
        s=c+d*h+y*h**3
        tc=lambda m: c**m+m*c**(m-1)*d*h+m*(m-1)//2*c**(m-2)*d**2*h**2
        qh=tc(k)-h*(Z+Y*d*h)
        A=-d*c**(k-1)
        B=-c**k*((k-1)*d**2*c**(k-2)-d*Z/c)
        V=sy.expand((d+y*h*h)*tc(k-1)-d*h*(Z/c+d*h*(Y*c-Z)/c**2)+A)
        P2=sy.Poly(qh**2*V+h*B*qh,h)
        assert not P2.nth(0) and not P2.nth(1)
        assert P2.nth(2).diff(y)==c**(3*k-1)
    print("two polar coefficients and surviving y slope checked",10)

def limits():
    count=0
    for k in range(3,26):
        mu=3*k-1
        for a in range(9):
            u=k+a*mu
            n=1+3*a
            v=u-n
            for b,d,j0 in [(u,mu,0),(v,mu-3,1)]:
                assert b==k-j0+a*d
                for i in range(3*b+1):
                    j=max(0,(u*i-b+n-1)//n)
                    assert mu*i-3*j<=d
                    assert (mu*i-3*j==d)==(i==1 and j==j0)
                    count+=1
            assert 2*mu-4==3*(2*k-2)
            assert u+v-1-a==(2*k-2)*n
    print("integer columns checked for degree and strictness",count)

def basis():
    # Recover basis multipliers from the top t coefficient, then test the converse.
    q,z,P,t=sy.symbols("q z P t")
    c,A,B=sy.Integer(3),sy.Integer(-2),sy.Integer(7)
    H=P*t**3-B*t**2-A*t
    U=[H**(j//3)*[1,P*t,P*t**2-B*t][j%3] for j in range(15)]
    for j,u in enumerate(U):
        assert sy.Poly(u,t).LC()==P**((j+2)//3)
        org=sy.cancel(u.subs({P:(1-c*z)*q**3+A*q**2+B*q,t:1/q}))
        assert org.is_polynomial(z,q)
    H0=sy.Poly(sum((P**(j%3)+2*j-7)*a for j,a in enumerate(U)),t)
    while not H0.is_zero:
        j=H0.degree()
        r=sy.cancel(H0.LC()/P**((j+2)//3))
        assert r==P**(j%3)+2*j-7
        H0-=sy.Poly(r*U[j],t)
    # Integrality in the second chart does not ensure the same at s=0.
    assert sy.cancel((1-H).subs({P:(1-c*z)*q**3+A*q**2+B*q,t:1/q})/c)==z
    print("normal form recovered in fifteen layers, z provides a failed descent example")

def parameters():
    z,q,k,y=sy.symbols("z q k y")
    for u,v in [(3,2),(4,3),(5,4),(11,7)]:
        n=u-v
        mu=(3*u-1)//n
        assert mu*n==3*u-1
        t=sy.symbols("t")
        assert ((mu-3)*u-mu*v)==-1
        assert mu*v==1+u*(mu-3)
        assert (mu-3)*(u-1)+mu*(v-1)+2*mu-4==2*mu*v-2
    print("leading rational map degree and ramification counts checked")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    inverse()
    jets()
    limits()
    basis()
    parameters()
