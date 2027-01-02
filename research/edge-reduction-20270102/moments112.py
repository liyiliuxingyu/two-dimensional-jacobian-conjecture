"""Check the rational approximations and the two remaining scalar conditions."""
import sympy as s
from fractions import Fraction as Q
from pathlib import Path
import importlib.util

def detformula():
    a,b,c,d,e,f,g,h,x,y,z,w=s.symbols("a b c d A B C D w1 w2 w4 K")
    # row labels 2 through 5 in the reduced 4 by 4 matrix
    M=s.Matrix([[a,2*w*x,3,e],[b,2*w*y,x,f],[c,0,0,g],[d,-4*w*z,0,h]])
    P=3*y-x**2
    C=lambda a,b,d:2*z*(3*b-x*a)+P*d
    assert s.expand(M.det()+2*w*(c*C(e,f,h)-g*C(a,b,d)))==0
    r=s.symbols("r")
    L=2*r-1
    eps=1/(3*r-1)
    A=lambda i:s.Rational(1,2)*r*eps**2*(r-1+r*(2-i))*(3-i)
    E=lambda i:2/L-3+i
    c4=s.factor(A(4)-A(0)*E(4)/E(0))
    c5=s.factor(A(5)-A(0)*E(5)/E(0))
    assert s.cancel(c4-2*r*(3*r+2)*L*eps**2/(6*r-5))==0
    assert s.cancel(c5-5*r*(6*r**2-2*r-1)*eps**2/(6*r-5))==0
    print("w4 coefficient",c4)
    print("w5 coefficient",c5)
    B=s.symbols("B")
    assert s.expand(16*w**2*z**2*g*((a*g-c*e)+2*w*x*g*B+3*g*B**2)-
                    (16*w**2*z**2*g*(a*g-c*e)+8*w**2*z*x*g*(4*w*z*g*B)+3*(4*w*z*g*B)**2))==0

def jet(g,k):
    r=k-1
    L=2*r-1
    eps=Q(1,3*r-1)
    kap=r*eps
    # Only the first five coefficients are needed for w.
    def power(c,m):
        v=[Q(1)]
        for i in range(1,m+1):
            v.append(sum(((c+1)*j-i)*g[j]*v[i-j]/i for j in range(1,min(i,len(g)-1)+1)))
        return v
    v=power(Q(1,r),5)
    # Compute via the rational series g^3 / f, with f the unrestricted
    # truncation of g^(k/r) through 6r (no gap assumed for this test).
    f=power(Q(k,r),6*r)
    R=power(Q(3),6*r)
    for i in range(1,len(R)):
        R[i]-=sum(R[i-j]*f[j] for j in range(1,i+1))
    assert R==power(Q(L,r),6*r)
    gamma=[None]+[R[3*L-2+j] for j in range(1,6)]
    top=Q(2,L)-3
    d=lambda i:r*eps**2*(r-1+r*(2-i))*(3-i)/2
    a=[(d(i)-d(0)*(top+i)/top)*v[i] for i in range(6)]
    b=[sum((3-m-Q(2+m-i,L))*v[m]*gamma[i-m] for m in range(i)) for i in range(6)]
    for j in range(2,6):
        u=Q(4-j,3)*v[j-1]
        a[j]-=u*a[1]
        b[j]-=u*b[1]
    c=lambda q:2*v[4]*(3*q[3]-v[1]*q[2])+(3*v[2]-v[1]**2)*q[5]
    det=6*kap*top*(a[4]*c(b)-b[4]*c(a))
    V=lambda i:a[i]*b[4]-a[4]*b[i]
    sq=16*kap**2*v[4]**2*b[4]*V(2)+8*kap**2*v[4]*v[1]*b[4]*V(5)+3*V(5)**2
    return det,sq,a,b,v,R

def residue(x,p):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,p)%p

def rational(p,g):
    r=2
    k=3
    q=s.symbols("q")
    def poly(a):return s.Poly(a,q,modulus=p)
    D=poly(sum(a*q**(6-i) for i,a in enumerate(g)))
    det,sq,a,b,v,R=jet(g,k)
    w=[Q(1)]
    # f = g*w = g^(3/2)
    for j in range(1,13):
        w.append((Q(g[j] if j<len(g) else 0)-sum(w[i]*w[j-i] for i in range(1,j)))/2)
    f=[sum(w[i-j]*g[j] for j in range(min(i,len(g)-1)+1)) for i in range(13)]
    assert not any(residue(x,p) for x in f[9:])
    A=poly(sum(residue(f[j],p)*q**(9-j) for j in range(9)))
    J=k*A*D.diff()-r*A.diff()*D
    assert J.degree()==1 and J.nth(0)==0
    gam=int(J.nth(1))%p
    Q3,rem=divmod(D**3,A)
    for j in (1,0):
        assert int(Q3.nth(j))%p==residue(R[9-j],p)
    for j in (1,2,3):
        c=rem.nth(8)
        assert int(c)%p==residue(R[9+j],p)
        rem=rem*poly(q)-A*int(c)
    u=A.exquo(poly(q))
    # Trace of multiplication by D^4 q^(j-4) in the square-free root algebra.
    t=poly(s.invert(poly(q),u).as_expr())
    def trace(T):
        h=0
        for i in range(u.degree()):
            h+=int((T%u).nth(i))
            T=T*poly(q)%u
        return h%p
    moment=[]
    for j in range(1,6):
        y=poly(q)**(j-4) if j>=4 else t**(4-j)
        moment.append(-r*trace(D**4*y)*pow(gam,-1,p)%p)
        assert moment[-1]==residue(R[7+j],p)
    print("k3 g leading",g[1:],"moments",moment,"det",residue(det,p),"square",residue(sq,p))

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    detformula()
    file=Path(__file__).resolve().parent.parent/"quadratic-edge-20270102"/"jets111.py"
    spec=importlib.util.spec_from_file_location("previous",file)
    old=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    for k in range(3,13):
        for j in range(4):
            g=[1]+[(-1)**(i+j)*(3*i+1-j*j) for i in range(1,3*k-3)]
            M=s.Matrix(old.jet(g,k))
            det,sq=jet(g,k)[:2]
            assert det==M.det()
            scaled=[c*2**i for i,c in enumerate(g)]
            u,v=jet(scaled,k)[:2]
            assert (u,v)==(det*2**(6*k),sq*2**(12*k-4))
    print("40 rational comparisons with six-row formula and two weights")
    for g in ([1,1,17,14,9,14],[1,1,10,5,14,5]):
        rational(19,g)
    print("PASS - rational tails, trace moments, reduction and weights")
