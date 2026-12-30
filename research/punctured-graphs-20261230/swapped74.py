"""Independent checks of the weighted swap and an explicit r=4 chart."""
from math import gcd
import sympy as s


def check():
    A,B,w,Y,S,T,z,v=s.symbols("A B w Y S T z v")
    a,b,c,d,e,f,r,t=s.symbols("a b c d e f r t",integer=True)
    assert s.expand(b*(r-1)*t+a*(d+r-1) -
        (d*(-b+a-1-f)+d+r-1) -
        (b*(r-1)*t+(a-1)*(r-1)+d*(b+f)))==0
    assert s.expand((r-1)*t+d*(-2-e)+d-r+1 -
        ((r-1)*t-d*(1+e)-r+1))==0
    cnt=0
    for deg in range(1,46):
        for alpha in range(0,16):
            for beta in range(1,12):
                if (alpha**2-1)%beta:
                    continue
                for tau in range(11):
                    rot={(j*(beta*tau+alpha))%deg for j in range(deg)}
                    assert len(rot)==deg//gcd(deg,beta*tau+alpha)
                    cnt+=1
    print("Slope exponent identities and cyclic orbit lengths",cnt)
    cnt=0
    for R in range(3,18):
        for K in range(1,18):
            U=1+(R-1)*K
            D=(R-1)*(U+1)
            assert gcd(D,U)==1 and U**2-1==D*K
            assert len({(-U*i)%D for i in range(1,U+1)})==U
            assert (R*K<=U)==(K==1)
            if K==1:
                assert all((U*i-1)//D==0 for i in range(1,U))
                assert (U**2-1)//D==1
            cnt+=1
    print("Composition and transverse degree constraints",cnt)
    # A genuine local model for the chart identities, not a Keller map.
    g=1+A**4*B
    h=1+A*B**4*g**11
    SS=A/g
    TT=-B*g**3
    W=1+S**4*T
    V=1+T**4*S
    assert s.cancel(W.xreplace({S:SS,T:TT})-1/g)==0
    assert s.cancel(V.xreplace({S:SS,T:TT})-h)==0
    assert s.cancel(SS.xreplace({A:S/W,B:-T*W**3})-S)==0
    assert s.cancel(TT.xreplace({A:S/W,B:-T*W**3})-T)==0
    jac=s.Matrix([S/W,-T*W**3]).jacobian([S,T]).det()
    assert s.cancel(jac+W)==0
    assert s.cancel(W*(S/W-T*W**3)-(S-T*W**4))==0
    assert s.expand(V.subs({T: (w-1)*Y**4,S:1/Y})-(1+Y**15*(w-1)**4))==0
    # S^4*T=T^4*S=-1 forces S^15=-1 (T=-1/S^4).
    assert s.cancel(V.subs(T,-S**(-4))-(1+S**(-15)))==0
    det=s.Matrix([W,V]).jacobian([S,T]).det()
    assert s.cancel(det.subs(T,-S**(-4))-15/S**12)==0
    G=(w-1)*Y**4
    F=1+(w-1)**4*Y**15
    assert s.cancel(F.xreplace({Y:1/G,w:F})-w)==0
    assert s.cancel(G.xreplace({Y:1/G,w:F})-1/Y)==0
    print("Two chart inverses and determinant; 15 transverse points; both compositions")
    for power in range(1,11):
        H=s.expand(S+W*(-T*W**3)**power)
        top=s.Poly(H,S,T).total_degree()
        assert top==5+16*power
        terms=[ij for ij in s.Poly(H,S,T).monoms() if sum(ij)==top]
        assert terms==[(4+12*power,1+4*power)]
    print("10 top monomials for arbitrary-base checks")


if __name__=="__main__":
    check()
