"""G196h-i. Symbolic expansion at the critical radius, and the n=31 support test."""
import sympy as sp
from graded14 import equations, check

if not __debug__:
    raise RuntimeError("Enable assertions")


def critical():
    w,B,Z,d,R,C,H,I,J=xs=sp.symbols("w B Z d R C H I J")
    X=1+B
    S0=d*w*X+R*w**2*(1-B+B**2)
    S=S0+C+H
    tB=3*B+Z
    tS=w*S0.diff(w)+tB*S0.diff(B)+I+J
    F=(-3*S**2+S*(2*tS-2*X*tB+d*w+6*X**2-3*X)-X**2*tS+X**3*tB
       -2*d*w*X**2-R*d*w**3-3*X**4+3*X**3-R*w**2*X)
    def odd(f):
        return sp.expand((f-f.xreplace({i:-i for i in (w,B,Z,H,J)}))/2)
    f=sp.expand(F-odd(F))
    M=odd(X*F)
    F0=(-4*d*w*B*X**2-8*R*w**2*B**3*X+5*d**2*w**2*B*X
        +d*R*w**3*B*(18*B**2+B-1)+R**2*w**4*(B**2-B+1)*(13*B**2-7*B+1))
    M0=(-4*d*w*B**2*(B**2+3)-8*R*w**2*B**3*(B**2+1)
        +5*d**2*w**2*B*(B**2+1)+18*d*R*w**3*B**4+R**2*w**4*B*(13*B**4+B**2-7))
    assert sp.expand(F.subs(dict.fromkeys((Z,C,H,I,J),0))-F0)==0
    assert odd(X*F0)==sp.expand(M0)
    Q=1+B**2
    linf=B*(B**2+3)*Z+3*(C+B*H)-Q*I-2*B*J
    linM=(1+6*B**2+B**4)*Z+3*Q*H-(1+3*B**2)*J+6*B*C-B*(B**2+3)*I
    for m,c in sp.Poly(f-F0+odd(F0)-linf,*xs).terms():
        assert sum(m[2:])>=2 and m[2]+sum(m[5:])>=1
    rem=M-M0-linM+3*B*(C**2+H**2)-d*w*(C+B*H)
    count=0
    for m,c in sp.Poly(rem,*xs).terms():
        assert sum(m[2:])>=2
        if not m[2]:
            assert sum(m[5:])>=1 and c%2==0
        count+=1
    diff=linM.subs({C:-B*H,I:-(3*B+Z)*H-B*J})
    expected=((1+6*B**2+B**4)*Z+Q*((3*H-J)-B**2*(3*H+J))
              +2*B**2*Q*(3*H+J)+B*(B**2+3)*Z*H)
    assert sp.expand(diff-expected)==0
    print("G196h critical expansions checked, classified terms",count)


if __name__=="__main__":
    critical()
    assert sp.isprime(157) and sp.sqrt(93).is_rational is False
    w,rows=equations(31,157,74,(12,8,6,4,2),True)
    assert w==(6,4,3,2,1)
    assert check(w,rows,37,157)
