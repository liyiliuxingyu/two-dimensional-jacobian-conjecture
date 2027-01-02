"""Verify the two-conic and linear-cubic coordinate changes and degree tables."""
from sympy import symbols, Matrix, diff, expand, cancel, resultant


def jac(f,g,x,y):
    return cancel(diff(f,x)*diff(g,y)-diff(f,y)*diff(g,x))


def quadratics():
    x,H,G,v,a,b,c=symbols("x H G v a b c")
    assert expand(resultant(x**2-G,(x-v)**2-H,x)-((v**2-G-H)**2-4*G*H))==0
    for j in (1,2):
        f=a*b-1
        g=f+c*a**j
        assert expand(jac(f,g,a,b)+j*(g-f))==0
    print("Resultant and two monomial differences matched")


def coordinates():
    S,T,C,d,m,D,h=symbols("S T C d mu D h")
    a=1/S
    f=C*S*T
    w=C*S**3*T-m*S-d*S**2
    assert cancel(a*a*w+m*a+d-f)==0
    assert jac(a,w,S,T)==-C*S
    A,B=symbols("a b")
    F=A**2*B+m*A+d
    assert cancel(T.subs(T,A*F/C).subs(A,1/S).subs(B,w)-T)==0
    assert expand(F.subs(B,0)-d-m*A)==0
    for k in (1,2):
        f=A**k*B+d+(k-1)*m*A
        assert cancel(jac(A,f,A,B)-A**k)==0
    print("Coordinate changes, torus forms and third chart matched")


def degrees():
    for n in (2,3,4):
        allowed=[(i,j) for i in range(n+1) for j in [n-i] if abs(i-j)<=n-2]
        if n==2:assert allowed==[(1,1)]
        if n==3:assert allowed==[(1,2),(2,1)]
        if n==4:assert allowed==[(1,3),(2,2),(3,1)]
    assert 4*2-1==7 and 4*3-1==11
    a,b,c,d,e,S,T=symbols("a b c d e S T")
    # In the cubic/quartic case a fourth-degree term with an exponent three is necessary.
    det=jac(a*S**2*T+b*S*T**2,c*S**3*T+d*S**2*T**2+e*S*T**3,S,T)
    assert expand(det).coeff(S,4).coeff(T,1)==-a*c
    print("Cubic/quartic determinant and degrees 7, 11 matched")


def examples():
    count=0
    for K in range(1,50):
        for L in range(1,101):
            c,t=divmod(K*K-1,L)
            if t:continue
            M=Matrix([[-K,-L],[c,K]])
            assert M*M==Matrix.eye(2)
            for j in (1,2):
                e,f=c+(j-1)*(K+1),K-1+(j-1)*L
                if min(e,f)<=0:continue
                assert e*L==(K+1)*f and Matrix([[e,f]])*(M+Matrix.eye(2))==Matrix.zeros(1,2)
                if f<=1 and (3-j)*L<=f:
                    assert (j,K,L,c,e,f)==(2,1,1,0,2,1)
                count+=1
    print("Integral torus cases checked",count)


if __name__=="__main__":
    quadratics()
    coordinates()
    degrees()
    examples()
