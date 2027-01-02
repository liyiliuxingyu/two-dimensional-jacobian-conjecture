"""Exact checks for G3272--G3279. Finite checks do not prove existence."""
from fractions import Fraction as R
import sympy as s

assert __debug__
t,a,b,k,r,v=s.symbols("t a b k r v")
l=s.symbols("l",nonzero=True)
t0=(l+1/l)/2
A1=(a-b*l)/(l-1/l)
A2=(a-b/l)/(1/l-l)
B1=-(r-1)*A1**2/l
B2=-(r-1)*A2**2*l
mom=(r-1)*(t0*(a**2+b**2)-2*a*b)/(2*(t0*t0-1))
assert s.cancel(B1+B2+mom)==0
prod=s.expand((l+A1*v+B1*v**2)*(1/l+A2*v+B2*v**2))
assert s.cancel(prod.coeff(v,2)-(A1*A2-(r-1)*(A1**2/l**2+A2**2*l**2)))==0
print("G3272--3273: both signed quadratic corrections from the two roots")

assert R(33,40)+(1+R(99,70))*R(67,100)/10<1
assert R(11,10)*R(67,100)+R(8,31)<1
assert (1-R(381,1000))/(1+R(381,1000))<R(67,100)**2
assert 2-R(99,70)>4*R(381,1000)**2
assert R(99,70)**2>2
assert (R(31,30)**2-8)**2>48
assert R(31,30)**2<8
print("G3154--3156: rational endpoint estimates and dodecagon bound")

def series(nu,stop):
    P=[s.Integer(1),2*nu*t]
    for i in range(1,stop):
        P.append(s.expand((2*(i+nu)*t*P[i]-(i+2*nu-1)*P[i-1])/(i+1)))
    return P

nu=s.Rational(1,3)
pos=series(nu,33)
neg=series(-nu,33)
count=0
for j in range(4,33,2):
    a1=(j+1)*neg[j+1]
    b1=(j-2*nu)*neg[j]
    Y=s.Poly(t*(a1*a1+b1*b1)-2*a1*b1,t)
    X=s.Poly(pos[j],t)
    assert X.gcd(Y).degree()==0 and X.count_roots(0,1)==j//2
    # Isolate roots of both functions at once, so no rounded sign is used.
    Z=Y.rem(X)
    assert Z.degree()<j and Z.eval(0)==0
    for (lo,hi),mul in (X*Z).intervals(eps=s.Rational(1,10**8)):
        if lo<=0 or hi>=1 or X.count_roots(lo,hi)==0:
            continue
        assert mul==1 and Z.eval((lo+hi)/2)<0
        count+=1
assert count==sum(range(2,17))
print("G3273: exact sign at all positive roots for even l=4..32:",count)

D0,D1,N0,N1,N2,C0,C1=s.symbols("D0 D1 N0 N1 N2 C0 C1")
u,H,G,X=s.symbols("u H G X")
N=N0+N1*u+N2*u**2
C=C0+C1*u
D=D0+D1*u
for R0 in range(3,15):
    p=2*R0-1
    m=3*R0-2
    top=s.Poly(p*N**(p-1)*D+s.binomial(p,2)*N**(p-2)*C**2,u,domain='EX') if R0<5 else None
    if top is not None:
        assert top.degree()==2*p-1 and top.LC()==p*N2**(p-1)*D1
    assert p*(3*p-2)-2*(p*m-p)==p
    assert R0*(3*p-2)-(p*m-p)==2*p-1
x,y=s.symbols("x y")
jac=lambda f,g:s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)
for R0 in range(3,19):
    S=y**R0/x**(R0-1)
    assert s.cancel(-S*jac(S,x/y)-(y/x)**(2*R0-2))==0
print("G3274--3277: endpoint exponents, leading coefficients and Jacobian")

tested=0
for R0 in range(2,85):
    for i in range(1,R0+1):
        for j in range(1,R0):
            assert i<=j or i*(R0-1)>=R0*j
            tested+=1
    for k0 in range(1,9):
        a0=1+k0*R0
        b0=1+k0*(R0-1)
        assert s.igcd(a0,b0)==1
        assert (R0-1)*a0+1==R0*b0
        if R0>=3 and a0<=3*(2*R0-1) and b0<=3*(2*R0-3):
            assert k0<=5 and (k0!=5 or R0>=5)
print("G3278--3279: candidate pairs of initial orders checked",tested)
