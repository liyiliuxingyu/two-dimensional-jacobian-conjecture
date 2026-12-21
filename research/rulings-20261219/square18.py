"""G261. Exact checks of both coordinate changes and the finite coefficient system."""
import sympy as S
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")

a,b,c,d,e,L,w,z,T,x,y=S.symbols("a b c d e L w z T x y")
P=a*T**5+b*T**4+c*T**3+d*T**2+e*T
R=a+b*L+c*L**2+d*L**3+e*L**4


def det(f,g,s,t):
    return f.diff(s)*g.diff(t)-f.diff(t)*g.diff(s)


def inverse():
    Z=L**4*w+R/L
    assert S.cancel(Z**2*det(1/L,Z,L,w)+(L**5*w+R)**2)==0
    u=(1/x-b)/a-c*x-(b*c+a*d)*x**2+y*x**4
    assert S.cancel(det(u,1/x,x,y)/x**2)==1
    W=S.expand(u**4/x-P.subs(T,u))
    negative={i:S.factor(W.coeff(x,i)) for i in range(-5,0)}
    condition=c*(b*b+a*c)+2*a*b*d+a*a*e
    assert all(negative[i]==0 for i in range(-5,-1))
    assert S.cancel(negative[-1]+condition/a**3)==0
    W0=S.cancel(W.subs(e,-(condition-a*a*e)/a**2))
    assert S.denom(W0).has(x)==False
    assert S.cancel(W0.subs(x,0).diff(y)+1/a**3)==0
    print("G261 inverse pole order one, coefficient",negative[-1])
    print("G261 w restriction slope",-1/a**3)


def coefficients(A,B):
    F=S.symbols("f:"+str(A))
    G=S.symbols("g:"+str(B))
    X=[S.Function(str(i))(w) for i in F]+[w**2]
    Y=[S.Function(str(i))(w) for i in G]+[w]
    K=sum(v*L**i for i,v in enumerate(X))
    H=sum(v*L**i for i,v in enumerate(Y))
    lhs=S.expand(det(K,H,L,w))
    rhs=(A-2*B)*(R+L**5*w)**2
    assert S.expand(lhs-rhs).coeff(L,10)==0 and lhs.as_poly(L).degree()==10
    for k in range(11):
        u=sum(i*f*g.diff(w)-j*g*f.diff(w)
              for i,f in enumerate(X) for j,g in enumerate(Y) if i+j==k+1)
        assert S.expand(lhs.coeff(L,k)-u)==0
    # For monomials L^i w^j, independently expand at t=0.
    theta=T**4*z-P
    tests=0
    for i in range(A+1):
        for j in range(7):
            f=theta**j
            low=(-P)**j
            if j:
                low+=j*z*T**4*(-P)**(j-1)
            assert all(s>=i for (s,),coef in S.Poly(f-low,T).terms() if coef)
            if i<=B:
                assert all(s>=i for (s,),coef in S.Poly(f-(-P)**j,T).terms() if coef)
            tests+=1
    print("G261",A,B,"coefficient identities 11, negative-power tests",tests)


def supports():
    count=0
    for r in range(1,81):
        s=4*r+1
        for A,B in [(7,4),(8,3)]:
            p,q=A*r+2,B*r+1
            if gcd(p,q)>1:
                assert A==8 and r%2
                continue
            assert 5*p>=5*q and s in (q,p//2)
            assert p+q==11*r+3 and gcd(s,p+q)==1
            for degree,cut,k0 in [(p,A,2),(q,B,1)]:
                maxL=[]
                for k in range(degree+1):
                    i=max(0,(s*k-degree+r-1)//r)
                    assert i+k<=degree*5
                    if 4*k-i==cut:
                        maxL.append(k)
                    assert 4*k-i<=cut
                assert maxL==[k0]
            count+=1
    print("G261 all upper support corners, 1<=r<=80",count)


if __name__=="__main__":
    inverse()
    coefficients(7,4)
    coefficients(8,3)
    supports()
