"""Exact checks for the ambient residue, Laurent signs and the product charts."""
import sympy as s
from math import gcd


def check():
    a,w,f,g,c,d,h,y,v,u,L=s.symbols("a w f g c d h y v u L",nonzero=True)
    S,T=s.symbols("S T",nonzero=True)
    i,j,k,t,r=s.symbols("i j k t r",integer=True)
    # Third row in the logarithmic basis is dR with R=g-G(a,f).
    p,q=s.symbols("p q")
    assert s.Matrix([[a**(1-r),0,0],[0,f,0],[-a*p,-f*q,g]]).det()==a**(1-r)*f*g
    for b in range(1,11):
        P=sum((j+1)*a**j for j in range(b))
        F=a**b*w+P
        assert s.cancel(a**(-b)*s.diff(F,w))==1
    print("Ambient determinant for symbolic r and 10 plane pullbacks")
    # Mixed-sign character f^s/a and the factor a'/a.
    for b in range(1,11):
        phi=f**b/a
        assert s.cancel(y*(d**2/phi-d)/(f**b-d*a)+d*y/f**b)==0
        factor=f**b*(f-d)
        assert not factor.subs(f,0) and not factor.subs(f,d)
    print("Denominator correction and two distinct zeros")
    count=0
    for B in range(1,11):
        for x in range(1,31):
            for z in range(1,31):
                if (x-1)%B or z%B:
                    continue
                # E_f divisible by B, B=s in G4491.
                assert B-z<=0
                count+=1
    print("Row signs",count)
    characters=0
    for K in range(-12,13):
        for U in range(1,11):
            if gcd(K,U)>1:
                continue
            for I in range(-12,13):
                for J in range(-12,13):
                    if K*J-U*I!=1:
                        continue
                    assert s.Matrix([[K,U],[I,J]])*s.Matrix([[J,-U],[-I,K]])==s.eye(2)
                    for R in range(1,9):
                        coeff=K+(R-1)*U
                        if abs(coeff)==1 and K>=0:
                            assert (K==1 and R==1) or (K==0 and U==1 and R==2)
                        characters+=1
    print("Unimodular substitutions and powers",characters)
    assert s.cancel((1-1/y)/(1-y)+1/y)==0
    assert s.cancel((v*S**2-c*S)/S+c-v*S)==0
    assert s.cancel(((v-c)*S**2-d*S)/S**2+c+d/S-v)==0
    for w0 in (v*S**2-c*S,(v-c)*S**2-d*S):
        assert s.cancel(s.Matrix([1/S,w0]).jacobian([S,v]).det())==-1
        for d1 in range(1,10):
            x=h/S+sum((k+1)*w0**k for k in range(d1+1))
            for root in (-1,1):
                M0=(x/v**(3*d1)).subs(S,root*v)
                M1=(x/v**(3*d1)).subs(S,v*(v-c)/(root*v))
                assert s.cancel(M0.subs(v,1/u)).subs(u,0)==s.cancel(M1.subs(v,1/u)).subs(u,0)==d1+1
    for e1 in range(1,6):
        for e2 in range(1,6):
            C=L*v**e1*(v-c)**e2
            assert s.cancel(s.diff(C/S,S)+(C/S)/S)==0
            D=s.diff(C,v)
            assert (D.subs(v,0)!=0)==(e1==1)
            assert (D.subs(v,c)!=0)==(e2==1)
    print("Two inverses, 36 leading comparisons, 25 singularity checks")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Python assertions required")
    check()
