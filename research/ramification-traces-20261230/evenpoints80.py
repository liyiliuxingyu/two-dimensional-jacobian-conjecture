"""Check the finite-w roots and the three counts independently."""
import sympy as sp
from math import gcd,comb
from fractions import Fraction as Q
from itertools import product
w,X,y,o,u=sp.symbols("w X y o u")
A=w*(1+15*w+72*w**2+144*w**3)
h=w*(1+60*w+768*w**2+4608*w**3+13824*w**4+18432*w**5)
R0=sp.Rational(32,3)
assert sp.expand(3*A.diff(w)*h-2*A*h.diff(w))==w
E=sp.expand(h**2-R0**2*A**3)
assert sp.expand(E-w**2*(144*w**2+56*w+9)/9)==0
print("j=2 leading pair only, E =",sp.factor(E))
jac=sp.Matrix([A*X**2,h*X**3]).jacobian([w,X]).det()
assert sp.expand(jac-w*X**4)==0
L=o*y-o**2*y**5/5-sp.Rational(4,5)
L2=o**2*y**5/5-o*y**3/3+sp.Rational(2,15)
for a,b in [(L,0),(L.diff(y),0),(L.diff(y,2),-4*o**2),(L2,(1-o)/3)]:
    assert sp.rem(a.subs(y,o**2)-b,o**3-1,o)==0
assert sp.expand((1-u/2-u**2/8)*(1+u/2)).coeff(u,2)==-sp.Rational(3,8)
assert sp.expand(y**3+sp.Rational(3,2)*(1-y**2)*y-1+(y-1)**2*(y+2)/2)==0

sample=0
for j,z in [(2,1),(4,2),(4,7),(4,9),(6,5),(8,4),(8,15),(10,16),(12,15)]:
    s=j+z
    M=5*j-2
    if M%s==0: continue
    P=sum(sp.Rational((-1)**i*comb(4,i),i*s-M)*w**(i*s) for i in range(5))
    p1=P.subs(w,1)
    G=sp.Poly(P-p1*w**M,w)
    assert G.degree()==4*s and G.nth(0)!=0
    assert sp.expand(w*P.diff(w)-M*P-(w**s-1)**4)==0
    g=gcd(s,M)
    assert G.gcd(G.diff()).monic()==sp.Poly((w**g-1)**4,w,domain=sp.QQ)
    sample+=1
print("polynomial center multiplicities",sample)
count=plus=0
for j,z in product(range(2,42,2),range(1,101)):
    s=j+z
    M=5*j-2
    t=2*z+1-j//2
    if t<1 or M%s==0 or 9*j>28*z+18:continue
    N=2*s
    d=6*j-2+3*t
    rho=3*s-M
    g=gcd(s,M)
    assert d==4*s+j+t==2*N+j+t
    assert 2*t==4*s-M and rho+N==5*z+2
    assert sum(Q((-1)**i*comb(4,i),i*s-M) for i in range(5))==Q(24,
        (0-M)*(s-M)*(2*s-M)*(3*s-M)*(4*s-M))*s**4
    assert 4*s-5*g+3+5*(g-1)+j+t==d-2
    h0=gcd(t,4*N)
    assert (t-h0)%2==0
    for B,D,B3 in [(1,g-1,0),(g,0,gcd(g,3)-1)]:
        conductor=48*s*s+16*(s-B)*rho-16*D+(4*B-1)*(3-4*N)-2*B3-(4*N-1)
        poles=4*N-2+12*N*(4*z+1)+16*s*j-20*(4*z+1)*B-16*D-2*B3
        assert conductor==poles
    count+=1
    plus+=int(z>=2*j-1 and g==h0==1)
print("degree identities",count,"of which in the coprime range",plus)
