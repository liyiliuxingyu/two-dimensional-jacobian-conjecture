"""Cross-checks for G281–290. No solution search over the complex numbers."""
from pathlib import Path
from math import gcd
import importlib.util
import sympy as sy

if not __debug__:
    raise RuntimeError("Use without -O")


def zero(f):
    value=sy.cancel(f)
    assert value==0,value


def first_edges():
    path=Path(__file__).resolve().parents[1]/"rulings-20261219"/"edges18.py"
    spec=importlib.util.spec_from_file_location("prior_edges",path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    rows=set(module.reverse(6))
    # This forward cutoff is only used after an exhaustive backward loop.
    assert max(r[1] for r in rows)==30 and rows==set(module.direct(6,30))
    result=sorted((a,L,a0,l,R,W,J) for D,a,L,a0,l,K,R,W,m,J in rows if D==6)
    print("G282 D=6 (a,L,a',l,R,W,Jmax)")
    for t in result:
        print(t)
    assert len(result)==12 and all(r[5]==1 for r in rows if r[0]==6)
    possible={D:set() for D in range(1,7)}
    for D,a,L,a0,l,K,R,W,m,J in sorted(rows):
        if a0 in possible[L]:
            possible[D].add(a)
        for j in range(2,m+1):
            u=j*(R-K)-W
            if u<3 or (gcd(j,u)==1 and u<=j) or (j,u)==(3,3):
                continue
            possible[D].add(a)
    assert possible[6]=={15,22,26,30}
    print("after J tests",sorted(possible[6]))
    counts=[0,0]
    for p in range(3,270):
        for q in range(2,p):
            if gcd(p,q)!=1:
                continue
            for m in [4,5]:
                j=2*m-3
                N=(p+q)*m-1
                s=N//gcd(j,N)
                good=(p%s==0 or q%s==0)
                assert good==((m-3)*p==m*q-1)
                if good:
                    assert s==p and j*p==N
                    assert (q*m-1)//p==m-3
                    counts[m-4]+=1
    print("terminal pairs p<270, multiplicities 4/5",counts)


def wedge(X,Y,s,t):
    return X.diff(s)*Y.diff(t)-X.diff(t)*Y.diff(s)


def surface():
    x,y,L,w,T,R,z=sy.symbols('x y L w T R z')
    g,h,k=sy.symbols('gamma sigma pi')
    def quad(t):
        return t*t-h*t+k
    q=x*x*y-g/x
    zero(wedge(1/x,q,x,y)+1)
    f=sy.expand(x*quad(q))
    zero(f-g*g/x-g*h-k*x+2*g*x*x*y+h*x**3*y-x**5*y*y)
    W=sy.expand(f**2*(q-h+f/g)-g*k*f)
    p=sy.Poly(W,x,y)
    assert p.degree(x)==15 and p.degree(y)==6
    zero(p.coeff_monomial(x**15*y**6)-1/g)
    zero(W.subs(x,0)-g**2*h*k+g**4*y)
    t=L*L*w+g*k*L+h-1/(g*L)
    zero(wedge(t,1/L,L,w)-1)
    zero(wedge(L*quad(t),t,L,w)-L**2*quad(t))
    H=w*L**3+g*k*L**2-1/g
    zero(L**2*quad(t)-H**2-h*L*H-k*L**2)
    ls,ws=1/R,R*R*(z-h)+R**3/g-g*k*R
    zero(t.subs({L:ls,w:ws})-z)
    zero(wedge(ls,ws,R,z)+1)
    # Eliminate x0' in the constant and linear coefficients of the Jacobian.
    a,b,c,d,e,f,v,s,ds=sy.symbols("a b c d e f v s ds")
    # y0'=d, y1=e, y1'=f, y2=v, x0'=a, x1=s*e, x2=c
    const=a*e-s*e*d+k/R**2
    linear=2*a*v+(ds*e+s*f)*e-s*e*f-2*c*d-h/R**2
    zero(linear-2*v/e*const-(ds*e**2-h/R**2-2*(c-s*v)*d-2*k*v/(R**2*e)))
    print("G285–287 chart, pole cancellation, both Jacobians, linear elimination: exact")


def shifted():
    s,w,L,E,k,h,u,t=sy.symbols("s w L E k sigma u t")
    H=L**3*w+k*L**2-u
    J=sy.expand((H**2+h*L*H+k*u*L**2).subs(L,t-E/(2*w)))
    F=(2*k-E)*E**2-8*u*w*w
    D=3*E**2-4*k*E
    B=D**2+16*k*u*w*w+24*h*w*(E*E-k*E)+2*(2*k-3*E)*F
    zero(4*J.coeff(t,4)-(4*k*k-20*k*E+15*E*E+4*h*w))
    zero(16*w*w*J.coeff(t,2)-B)
    zero(64*w**4*J.coeff(t,0)-(F**2-4*h*w*E*F+16*k*u*w*w*E**2))
    print("G288 shifted determinant t^4,t^2,t^0: exact")


def low():
    w,k,h,u=sy.symbols("w k sigma u")
    e,f,b,v=sy.symbols("e2 e3 g2 g1")
    def trunc(F):
        return sum(val*w**i for (i,),val in sy.Poly(F,w).terms() if i<=4)
    def inv(F,t):
        p=sy.Poly(F,w)
        return sum(val*w**i/(t-2*i) for (i,),val in p.terms() if i<=4 and 2*i!=t)
    # Low scalar terms in normalized variables up to degree four.
    E=1+e*w*w+f*w**3+sy.Symbol("e4")*w**4
    G=1+v*w+b*w*w+sy.Symbol("g3")*w**3+sy.Symbol("g4")*w**4
    A=inv(4-20*E+15*E**2+4*h*w-5*G,3)
    D=trunc(3*E*E-4*E)
    F=trunc((2-E)*E*E-8*u*w*w)
    B=D*D+16*u*w*w+24*h*w*(E*E-E)+2*(2-3*E)*F
    C=inv(B-3*A*G,5)
    R=trunc(C*G-F*F+4*h*w*E*F-16*u*w*w*E*E)
    zero(R.coeff(w,1)-8*v)
    zero(R.coeff(w,2).subs(v,0)-16*e+8*b-32*u)
    zero(R.subs({v:0,b:2*e+4*u}))
    E=k+E-1
    q=k*e+u/k
    Q=q*w+sy.Symbol("q2")*w**2+sy.Symbol("q3")*w**3
    I=[u**2,-h*u,-k*u,k*h-2*u*w,k**2+h*w,2*k*w,w*w]
    X=[sy.Integer(0)]*7
    X[5]=w*w
    for i in range(5,0,-1):
        rhs=trunc(I[i]-i*X[i]*E.diff(w)+X[i].diff(w)*E-(i+1)*X[i+1]*Q.diff(w))
        if i%2:
            zero(rhs.coeff(w,(i-1)//2))
        X[i-1]=inv(rhs,i-1)
    checks=[(4,5,2*k*w+4*e*w**3+13*f*w**4/4),
            (3,4,k**2+h*w+(2*k*e+5*q)*w*w+(3*k*f+10*Q.coeff(w,2)/3)*w**3),
            (2,3,k*h+(3*k*Q.coeff(w,2)+5*h*e/2)*w**2),
            (1,2,-k*u-3*k*k*q+(3*h*q-k*h*e)*w)]
    for i,j,val in checks:
        zero(sum(X[i].coeff(w,s)*w**s for s in range(j))-val)
    print("G289 scalar low terms 0..4, vanishing resonances 2/1/0 and four jets: exact")


def pivot():
    n,i,z=sy.symbols("n i z")
    d=4*n-3
    e=2*i-3
    f=4*n+2*i-5
    P=15*z**3-45*z*z-15*d*z-(8*n-5)*d
    A=(5*z-15)/d
    C=(3*A*z-15)/(8*n-5)
    M=1/z+3*z*(A+5*z/e)/f
    R=45*z*z+15*(e+d)*z+e*f+(8*n-5)*(e+d)
    zero((C*z-1)*d*(8*n-5)-P)
    zero(sy.discriminant(P,z)+518400*n**2*(3*n-1)*(4*n-3))
    zero(z*e*f*M-R-(e+d)/d*P)
    zero(sy.discriminant(R,z)-180*(i*i-4*i*n-4*i-12*n*n+20*n))
    zero(sy.expand(sy.rem(P,R,z)).coeff(z,1)-4*(4*i*i+(14*n-1)*i+4*n*(3*n-10))/3)
    zero(z*(24-12*z)/(3-4*n)-4-4*P.diff(z)/(15*d))
    print("G290 cubic, both discriminants, remainder, two pivots: exact")


if __name__=="__main__":
    first_edges()
    surface()
    shifted()
    low()
    pivot()
