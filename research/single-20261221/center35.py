"""G878--898. Algebra, local diagonal and residue checks over QQ."""
from fractions import Fraction as F
from math import comb
from sympy import symbols, diff, expand, cancel, binomial, simplify, Function, Rational


def jac(U,V,x,y):
    return diff(U,x)*diff(V,y)-diff(U,y)*diff(V,x)


def diagonal():
    x, z, w, t = symbols('x z w t')
    for m in range(2, 102):
        p=2*m-1
        # E_j normalized by c H^(p-2*j)/P(0), times z^(j+1)
        row=[F(1)]
        for j in range(1,m):
            row=[2*(p-2*j+2)*u/(2*j+1) for u in row]+[F(comb(2*m,2*j),2*j+1)]
        row=[2*u for u in row]+[F(1)]
        assert row==[comb(m,j)*2**(m-j) for j in range(m+1)]
        if m<=6:print("p, recurrence",p,tuple(int(u) for u in row))
        if m<=12:
            # project v=(x+w)/2, H*s=t*(x-w)/2
            pol=sum(comb(2*m,2*j)*(x+w)**(2*j)*(t*(x-w))**(2*m-2*j) for j in range(m+1))
            assert expand(expand(pol).coeff(x,m).coeff(w,m)-binomial(2*m,m)*(1-t*t)**m)==0
    print("100 recurrences; 11 independent diagonal projections")


def compare():
    x,w,v=symbols("x w v")
    P,B,C,Q,D,h,G=[Function(s)(x) for s in "PBCQDhG"]
    for p in range(3,24,2):
        m=(p+1)//2
        U=P*w*w+B*w+C
        V=Q*w**p+D*w**(p-1)+x*w
        bracket=expand(jac(U,V,x,w))
        r=bracket.coeff(w,p+1)
        sub=bracket.coeff(w,p)
        assert expand(r-p*diff(P,x)*Q+2*P*diff(Q,x))==0
        phi=p*B*Q-2*P*D
        psi=diff(P,x)*D-B*diff(Q,x)
        assert expand(diff(phi,x)+(p+1)*psi-sub)==0
        assert expand(diff(P,x)*phi+2*P*psi-r*B)==0
        # no assumption on the even coefficients of V
        E=[Function("E"+str(i))(x) for i in range(m)]+[0]
        odd=sum(E[i]*v**(2*i+1) for i in range(m))
        even=sum((x+2*i)**2*v**(2*i) for i in range(m))
        J=expand(jac(P*v*v+G,odd+even,x,v))
        assert expand(J-jac(P*(w-h)**2+G,(odd+even).subs(v,w-h),x,w).subs(w,v+h))==0
        for j in range(m+1):
            predicted=(2*j+1)*diff(G,x)*E[j]+(2*j-1)*diff(P,x)*E[j-1]-2*P*diff(E[j-1],x)
            assert expand(J.coeff(v,2*j)-predicted)==0
    print("coefficients before and after changing the center: p=3..23 odd")


def pole():
    x,p1,p2,F0,F1,H0,c0,m=symbols("x p1 p2 F0 F1 H0 c0 m",nonzero=True)
    # G880, P=p1*x+p2*x^2; m=(p+1)/2
    P=p1*x+p2*x*x
    H=-F0/2
    K=F1/(2*m)-F1/2-F0*p2/(2*p1)
    h=H/x+K+H0*x
    G=c0*x-P*h*h
    a=cancel(diff(G,x)/h**2)
    assert cancel(a.subs(x,0)-p1)==0
    a1=cancel(diff(a,x).subs(x,0))
    assert cancel(a1*H+2*p1*K)==0
    assert cancel((2*p2-a1)/p1+2*a1/p1+(2-2/m)*F1/F0)==0
    print("nonzero effective pole: zero of G880a checked with symbolic data")


def two_charts():
    t,X,W,Q=symbols("t X W Q",nonzero=True)
    count=0
    for u in [2,3]:
        for c in range(3,43):
            k=c*u-1
            p=k-u-2
            if p<3 or p%2==0: continue
            assert 1<=c-2<=(p+1)//2
            assert (p+u-1)//u==c-2 and (p-1+u-1)//u>=c-3
            assert simplify(jac(X**u/t,1/X,t,X)*(X**u/t)**(c-2)*(1/X)**(p+1)-t**(-c))==0
            for n in (2,p):
                # G897b: calculate the full top coefficient in W
                lead=(t**(-c*n)*X**(k*n)*(X+2)**n).subs(t,X**u/W).subs(X,1/Q)
                assert cancel(lead-W**(c*n)*(1+2*Q)**n)==0
            count+=1
    print("power and leading term transport",count,"parameter pairs")


if __name__=="__main__":
    diagonal()
    compare()
    pole()
    two_charts()
    print("OK")
