"""Exact Laurent projections, exterior derivative norms, and width checks."""
from math import gcd
import sympy as s


def check():
    A,B,z,v=s.symbols("A B z v")
    g=A**4*B+1+A
    f=A**2*(1-A)*B-1
    assert s.cancel(f.subs(B,(z-1-A)/A**4)-(z-1)/A**2+z/A)==0
    assert s.cancel(g.subs(B,1/(A**2*(1-A)))-1/(1-A))==0
    print("An extra finite puncture: Q=2, r=4")
    f=(1-A)*B-1
    for r in range(2,15):
        P=sum(A**j for j in range(r))
        g=A**r*B+P
        assert s.expand((1-A)*g-1-A**r*f)==0
        L=f.subs(B,(z-P)/A**r)
        assert s.cancel(L-(z-1)/A**r+z/A**(r-1))==0
        jac=s.Matrix([f,g]).jacobian([A,B]).det()
        assert s.cancel(jac.subs(B,(z-P)/A**r)-A**r*s.diff(L,A))==0
        R=v*A**r+z*A+1-z
        assert s.expand(jac+g+r*A**(r-1)*f)==0
        N=s.Poly(s.cancel((-1)**r*s.resultant(R,s.diff(R,A),A)/v**(r-1)),v)
        assert N.degree()==1
        assert s.cancel(N.LC()/(z-1)**(r-1))==-r**r
        assert s.cancel(N.nth(0)/z**r).is_Integer
    print("13 families with p=1-r: degree d=r, zero projection 1, norm degree 1")
    for d in range(1,10):
        F=3*A**d+A+4
        R=F-v
        S=A*s.diff(F,A)
        N0=s.cancel(s.resultant(R,S,A)/s.LC(R,A)**d)
        assert s.Poly(N0,v).LC()==d**d
        for r in range(2,9):
            prodA=(-1)**d*R.subs(A,0)/s.LC(R,A)
            for sign in (1,-1):
                num,den=s.fraction(s.cancel(N0*prodA**(sign*(r-1))))
                assert s.degree(num,v)-s.degree(den,v)==d+sign*(r-1)
    print("126 degree comparisons for the two monomial charts")
    trials=[0,0,0]
    for r in range(2,9):
        for j in range(1,11):
            for p in range(1,16):
                d=p+r*j
                for v0 in range(1,75):
                    for b in range(1,15):
                        if b*v0%d:
                            continue
                        if b>=2:
                            ell=j+v0
                            h=gcd(d,ell)
                            assert b*p*ell>=h*(d-b*(r-1)*j)
                            trials[0]+=1
                        ell=j-v0
                        h=gcd(d,ell)
                        assert b*j%h==0
                        assert b*j*(p+r*v0)>=h*(d-b*(r-1)*j)
                        trials[1+(b==1)]+=1
    print("Bounds: positive k, negative k with b>=2, negative k with b=1",*trials)
    print("Local checks only; no geometric existence assumed.")


if __name__=="__main__":
    check()
