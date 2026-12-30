"""Norm, centre and monomial tests. The examples impose no Keller conditions."""
from math import gcd
from sympy import symbols, cancel, expand, Poly, diff, resultant, together
if not __debug__:
    raise RuntimeError("Enable assertions")

b,x,y,v,S,T=symbols("b x y v S T")
def norm(F,q,d):
    f=Poly(F,x)
    assert f.degree()==q and f.LC()==b**d and F.subs(b,0)==1
    D=Poly(cancel(resultant(F-v,diff(F,x),x)/b**(d*q)),v)
    H=Poly(expand(D.as_expr()/D.LC()),b,v)
    assert H.degree(v)==q-1
    return H.as_expr()

def check(K,e,q,k,p,powers):
    M=K+e+1
    assert gcd(K,M)==1
    r=q%K
    s=(1+r*M)//K
    d=(1+q*M)//K
    assert s*K-M*r==1 and K*d==q*M+1
    u=M-p*K
    assert u>0
    def F(b,y):
        return 1+b**s*y**r*sum((b**M*y**K)**i for i in powers)
    A=F(b,y)
    delta=(-1)**M if K==1 else 1
    assert cancel(F(-b/A**K,delta*A**M*y)-1/A)==0
    P=b**k+b**(-p)
    R=expand(F(b,x-P))
    assert Poly(R,b).degree()==d+q*k
    assert cancel(Poly(R,x).nth(q-1)+q*b**d*P)==0
    B=norm(R,q,d)
    assert expand(B.subs(b,0)-(v-1)**(q-1))==0
    for (j,i),c in Poly(B,b,v).terms():
        assert c!=0 and j*K+i<=q-1
    assert cancel(B.subs({b:-b/v**K,v:1/v},simultaneous=True)-
                  (-1)**(q-1)*B/v**(q-1))==0
    if K>1:
        assert cancel(F(S**(-K),S**M*T)-(S+T**r*sum(T**(K*i) for i in powers))/S)==0
        assert cancel(diff(S**M*T,T)*(-diff(S**(-K),S))-K*S**e)==0
    print("simple",K,e,q,d,k,p,"terms",len(Poly(B,b,v).terms()))

for row in [(1,1,2,1,1,[0,2]),(1,1,3,1,2,[0,1,3]),
            (1,2,4,1,2,[0,1,2,4]),(1,2,5,2,0,[1,2,5]),
            (2,2,5,1,2,[0,2]),(3,3,2,1,0,[0]),
            (3,4,4,1,2,[0,1]),(4,4,3,1,2,[0])]:
    check(*row)

for h in range(2,8):
    F=expand((b**h*x+1)**2+b)
    H=norm(F,2,2*h)
    assert H==v-b
    assert cancel(H.subs({b:b/v**2,v:1/v},simultaneous=True)-H/v**2)==0
print("six repeated initial polynomials: discriminant v-b and reciprocal weight 2")
