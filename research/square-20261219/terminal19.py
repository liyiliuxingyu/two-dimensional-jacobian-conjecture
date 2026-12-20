"""Exact tests for G301 and G303–308, independent from the matrix checks."""
from fractions import Fraction as Q
from math import gcd
from itertools import product
import sympy as s

if not __debug__:
    raise RuntimeError("Assertions required")


def zero(f):
    g=s.cancel(f)
    assert not g,g


def splits():
    rows=[]
    for m in range(2,6):
        J=5*m-6
        for l in range(2,2+m*J):
            D=Q(l*J,m*(l-1))
            T=Q(J,l-1)
            f=D.denominator
            if (D>=5 or not l%m or (l*J)%m or
                    (l-1)%f or f>m or (f*T).denominator!=1):
                continue
            rows.append((m,l))
            print("G301 m,l,D,T0,f",m,l,D,T,f)
    assert rows==[(2,3),(2,5),(3,4),(3,7),(3,10),(4,22)]
    n1=n2=0
    for p in range(3,320):
        for q in range(2,p):
            if gcd(p,q)!=1:
                continue
            S=p+q
            for m,J in [(1,3),(2,4),(3,9),(4,14),(5,19)]:
                for a in range(1,J+1):
                    for k in {p,q}:
                        if k%a:
                            continue
                        t=k//a
                        v=Q(J*t,S*m-1)
                        if v.denominator!=1 or gcd(t,S*v.numerator)!=1:
                            continue
                        if m==1:
                            assert (p,t,v) in [(2*q+1,q,1),(2*q-2,q-1,1)]
                            n1+=1
                        elif m==4:
                            assert 3*p==4*q-1 and (v,t)==(2,p)
                            assert p>=5
                            n2+=1
                        elif m==5:
                            r=(t-1)//5
                            assert t==5*r+1 and r>=1 and v==1
                            assert (p,q) in [(14*r+3,5*r+1),(10*r+2,9*r+2),(15*r+3,4*r+1)]
                        else:
                            raise AssertionError((m,p,q,t,v))
    print("G301 p<320, J=3,14 qualifying data",n1,n2)
    for q in range(2,400):
        for p in [2*q+1,2*q-2]:
            if not(p>q and gcd(p,q)==1):
                continue
            E=Q(3,p+q-1)
            assert int(3*p*E)-4<=3
            assert (int(3*q*E)>=4)==((p,q)==(4,3))
    print("G304 V linear coefficient exception through q=399 checked")


def symmetric():
    L,W,b,k=s.symbols("L W b k")
    d0,d1,c=s.symbols("b0 b1 c")
    x,L1,W1,h=s.symbols("z l w h")
    A,C,B=s.symbols("A C B")
    AL,AW,BL,BW,CL,CW=s.symbols("AL AW BL BW CL CW")
    J=(AL+x*BL+L1*B)*(CW+c*W1)-(AW+x*BW+W1*B)*(CL+c*L1)
    H=s.Symbol("H")
    val=s.expand(2*x*J.subs({L1:L1/(2*x),W1:W1/(2*x)}))
    even=(val+val.subs(x,-x))/2
    zero(even.subs(x**2,H)-(2*H*(BL*CW-BW*CL)+B*(L1*CW-W1*CL)+c*(AL*W1-AW*L1)))
    zero(((x-h)**3+(-x-h)**3)/2+3*h*x**2+h**3)
    p,q=4*b+1,3*b+1
    a,ap,d,dp=s.symbols("a ap d dp")
    # Highest homogeneous coefficient after division by L^5 W^p.
    left=(2*k*(d1*(q*d-b*k*dp)-b*d0*dp)+(d0+d1*k)*(6*(q*d-b*k*dp)-k*dp)
            +k*ap-6*(p*a-b*k*ap))
    right=((6*b+1)*k*ap-6*p*a+d0*(6*q*d-(8*b+1)*k*dp)
             +d1*k*(8*q*d-(8*b+1)*k*dp))
    zero(left-right)
    u,v,w=s.symbols("u v w")
    D=1+u*k+v*k*k+w*k**3

    def f(i):
        value=s.Integer(0)
        for j in range(i+1):
            value+=s.prod(p/q-e for e in range(j))*s.expand((D-1)**j).coeff(k,i)/s.factorial(j)
        return s.factor(value)

    def R(i):
        return (((6*b+1)*i-6*p)*f(i)+p/q*(6*q-(8*b+1)*i)*D.coeff(k,i)
                +b*p*u/q**2*(8*q-(8*b+1)*(i-1))*D.coeff(k,i-1))

    V=(2*b+1)*u*u/(2*q)
    W=(2*b+1)*(b+1)*u**3/(6*q*q)
    zero(R(0))
    zero(R(1))
    zero(R(2)+10*b*p*(v-V)/q)
    zero(R(3).subs(v,V)+12*b*p*(w-W)/q)
    zero(f(5).subs({v:V,w:W})+b*(b+1)*(2*b+1)*(4*b+1)*u**5/(120*q**5))
    print("G305 even part, leading operator, four jets and fifth coefficient: exact")


def systems():
    L,T,z,w,r=s.symbols("L T z w r")
    e=s.symbols("a:6")
    P=sum(a*L**i for i,a in enumerate(e))
    for name,d,a,b,i,j in [("A",2,4,3,1,1),("B",1,14,5,3,1),
                             ("C",1,10,9,2,2),("D",1,15,4,3,1)]:
        m,n=6-d,4//d-1
        p,q=a*r+i,b*r+j
        eps=a*j-b*i
        assert a+b-1==6*n and i+j-1==n and sorted([m*i-a,m*j-b])==[0,1]
        zero(a*q-b*p-eps)
        if d==1:
            zero(19*(5*r+1)-5*(p+q)+1)
        else:
            zero(3*p-4*q+1)
        for t in range(1,200):
            ok=(name!='C' or t%2==1) and (name!='D' or t%3!=2)
            assert (gcd(a*t+i,b*t+j)==1)==ok
        F=T**6*P.subs(L,1/T)
        W=T**m*z**d-F
        top=P.subs(L,1/T)+W/T**6
        zero(top-(z/T)**d)
        zero(eps*top**n*(-1/T**2)*W.diff(z)+eps*d*z**3)
        print("G306",name,"m,n,eps",m,n,eps)
    alpha,beta,gamma,delta,eta=e[:5]
    zero(s.expand((P-e[5]*L**5)**3).coeff(L,4)/3-
         (gamma*(beta**2+alpha*gamma)+2*alpha*beta*delta+alpha**2*eta))
    m=0
    for d in (1,2):
        for pars in [(1,2,-1,0,3,4),(1,0,1,1,-3,2),(1,-1,0,1,2,1)]:
            # Direct recursive reversion of 1/z = L/R(L)^(1/d) modulo sixth order.
            f=P.subs(dict(zip(e,pars)))
            u=s.Symbol("u")
            t=1/u
            for i in range(5):
                y=s.Symbol("c")
                g=t+y*u**i
                eq=(g*u)**d*sum(a/g**k for k,a in enumerate(pars))-1
                part=s.series(eq,u,0,i+2).removeO().expand().coeff(u,i+1)
                y0=-part.subs(y,0)/part.diff(y)
                t+=s.cancel(y0)*u**i
            zero(4*t.expand().coeff(u,4)+s.expand(f**(4//d)).coeff(L,5))
            m+=1
    print("G307 direct inverse jets",m)
    h,k,g,p,p1,y,y1,b,b1,f,f1,t,t1,v,r=s.symbols("h k g p p1 y y1 b b1 f f1 t t1 v r")
    # x0'=p*v, x1=p*y, x2=f, x3=h, y0'=v,y1=y,y2=b,y3=k.
    a=3*p*v*k+2*(p1*y+p*y1)*b+f1*y-p*y*b1-2*f*y1-3*h*v
    zero(a-3*(p*k-h)*v-2*p1*y*b-y*(f1-p*b1)+2*(f-p*b)*y1)
    print("G308 third Laurent identity: exact")


if __name__=="__main__":
    splits()
    symmetric()
    systems()
