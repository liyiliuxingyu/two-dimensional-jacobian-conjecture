"""Logarithmic norm on a hyperbola: exact resultants and integer constraints."""
from math import gcd
import sympy as s


def check():
    A,B,z,v=s.symbols("A B z v")
    dlog=lambda f: A*s.diff(f,A)
    f=A**3*B**2-3*A**2+5*B+3*A*B**4-A*B+4
    L=f.subs(B,(1+z)/A)
    assert s.cancel(dlog(L).subs(z,A*B-1)-(dlog(f)-B*s.diff(f,B)))==0
    general=limits=0
    for k in range(1,6):
        for q in range(1,6):
            d=k+q
            H=3*A**d-5*A**q+2*A+7
            R=H-v*A**q
            S=dlog(H)-q*H
            # Divide the resultant by lc(R)^d * (prod roots of R)^q.
            N=s.cancel(s.resultant(R,S,A)/(3**d*(s.Rational(7,3)*(-1)**d)**q))
            assert s.Poly(N,v).LC()==k**k*(-q)**q
            assert s.Poly(N,v).degree()==d
            # Also compute the norm by a determinant of multiplication.
            C=s.zeros(d)
            for j in range(d-1):
                C[j+1,j]=1
            for i in range(d):
                C[i,d-1]=-s.Poly(R,A).nth(i)/3
            mat=s.zeros(d)
            for (i,),val in s.Poly(S,A).terms():
                mat+=val*C**i
            assert s.cancel(mat.det(method="domain-ge")-N*C.det()**q)==0
            general+=1
            for h in range(1,d+1):
                if d%h:
                    continue
                D=d//h
                H=(A**D-2)**h
                S=dlog(H)-q*H
                assert s.expand(S-(A**D-2)**(h-1)*(k*A**D+2*q))==0
                N0=s.Poly(s.resultant(H-v*A**q,S,A),v)
                assert N0.degree()==d and min(i for (i,) in N0.monoms())==d-D
                limits+=1
    print("Norm resultant and multiplication determinant",general)
    print("Scaled derivative and first nonzero coefficient",limits)
    a,b,c,e,u,i,j,d=s.symbols("a b c e u i j d")
    I=a*i-c*(d-j)-d*(a-c-1-e)
    J=d-(b*i-a*(d-j)-d*(b-a-1-u))
    assert s.expand(I-(a*i+c*j+d*(1+e-a)))==0
    assert s.expand(J-(d*(b-u)-b*i-a*j))==0
    assert s.Matrix([I,J]).jacobian([i,j]).det()==b*c-a**2
    print("Affine update exponents and determinant")
    cases=[0,0,0]
    for k in range(1,34):
        for q in range(1,34):
            d=k+q
            for t in range(1,55):
                ell=q+t
                h=gcd(d,ell)
                for b in range(2,32):
                    if b*t%d:
                        continue
                    if ell<d:
                        assert h*d<2*k*ell
                    else:
                        assert b*k%h==0 and h*d<=b*k*ell
                    assert b*k*ell+d>h*d
                    cases[(ell>d)-(ell<d)+1]+=1
    print("Integer comparisons (short, equal, long)",*cases)
    print("Exact local checks only.")


if __name__=="__main__":
    check()
