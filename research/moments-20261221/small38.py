"""Two finite-height boundary points of the Laurent moment construction."""
import sympy as S
from sympy import binomial, symbols, expand, Rational as Q, diff, factor
s,v,A,B,C=symbols("s v A B C")


def project(n,W,R):
    U=expand(W**2+R)
    x=symbols("x")
    k=3*n//2
    delta=expand(U.subs(v,1/x)*x**n-1)
    out=0
    for l,h in [(k,1),(-n//2,-Q(3,8))]:
        power=S.Integer(1)
        for j in range((l+n-1)//2+1):
            if j:
                power=expand(power*delta)
                power=sum(a*x**i for (i,),a in power.as_poly(x).terms() if i<l+n)
            out+=h*binomial(Q(l,n),j)*power*x**(k-l)
    out=expand(out)
    assert out.coeff(x,k+n)==0
    V=sum(out.coeff(x,k-i)*v**i for i in range(k+1))
    moments=[out.coeff(x,k+i+1) for i in range(n-1)]
    print("n",n,"moments",*[factor(w) for w in moments])
    assert expand(V-W**3-Q(3,2)*W*R-Q(3,8)*B**2*v**(n//2-2))==0
    return U,V,moments


def proof(n,W,R,a,c2,tau):
    P,Q_,ms=project(n,W,R)
    def test(f):
        num,den=factor(f).as_numer_denom()
        if n==6:
            assert expand(den.subs(C,1))!=0
            num=S.rem(num,C**2-c2,C)
        assert expand(num)==0,num
    def der(f):
        return diff(f,s)+(diff(c2,s)/(2*C))*diff(f,C)
    subs={A:a,B:s}
    if n==4:
        subs[C]=0
    for f in ms[:-1]:
        test(f.subs(subs))
    test(ms[-1].subs(subs)-tau)
    U,V=P.subs(subs),Q_.subs(subs)
    J=der(U)*diff(V,v)-diff(U,v)*der(V)
    test(J-n*der(tau))
    print(" tau",tau,"Jacobian",factor(n*der(tau)))


proof(4,v**2+A,B*v+C,-1/s**2,S.Integer(1),-s**3/16)
proof(6,v**3+A*v,B*v**2+C,2*C/s,1+s**3/6,C*s**2/16)
