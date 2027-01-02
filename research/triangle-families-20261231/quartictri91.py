"""Exact identities for the complete (3,4) triangle test."""
from sympy import symbols, expand, factor, discriminant, Poly, Rational as QQ
a,b,p,x,u,k,v,h,l,C,t,w,r=symbols("a b p x u k v h l C t w r")
c=p-a
A=x+b
B=x-3*b
P=expand(a*A**2+B*A*c+a**2*c**2)
Q=expand(B*A**3+6*a**2*A**2*c+3*a*B*A*c**2+(B**2-2*a**3)*c**3)
X=u**3-3*a*u+3*b
Y=(X+b)*u+c*(u**2-2*a)
assert expand(Y**3-3*P.subs(x,X)*Y-Q.subs(x,X))==0
assert expand(P-p*x**2-2*b*(2*a-p)*x-((4*a-3*p)*b**2+a**2*c**2))==0
assert Q.coeff(x,4)==1 and Q.coeff(x,3)==0
assert expand(Q.coeff(x,2)+6*b**2-p**3-3*p*a**2+4*a**3)==0
assert Q.coeff(x,1).subs(b,0)==0
print("slope",factor(Q.coeff(x,1)))
even=expand((Q.coeff(x,2)-6*P.coeff(x,0)).subs(p,1))
assert expand(even.subs(a,QQ(1,2))-QQ(7,8))==0
assert expand(8*even.subs(b,0)-7+(2*a-1)**3*(6*a+1))==0
print("even",factor(8*even.subs(b,0)-7))
# k != 0. Change variables v=2a-p, h=k^2.
def change(f):
    return expand(f.subs({a:(v+p)/2,b:k/(2*v)})).subs(k**2,h)
F=2*v**5+3*p*v**4+t*v**2+6*h
G=-v**6+2*p**2*v**4+w*v**2-8*h*v+4*p*h
assert expand(4*v**2*change(l-Q.coeff(x,2))-F.subs(t,4*l-5*p**3))==0
assert expand(16*v**2*change(C-P.coeff(x,0))-G.subs(w,16*C-p**4))==0
E=expand(-4*G-(2*v-3*p)*F)
assert expand(E-(p**2*v**4-2*t*v**3+(3*p*t-4*w)*v**2+20*h*v+2*p*h))==0
print("eliminant",E)
# Normalize p=1. A common cubic divides E and F.
A0=15*r
B0=225*r**2-24*r
C0=B0*r/(10*r-1)
t0=-8*r
D=v**3+A0*v**2+B0*v+C0
j=3-2*A0
subs={p:1,h:r*C0/2,t:t0,w:(3*t0-B0-r*A0)/4}
assert factor(E.subs(subs)-D*(v+r))==0
R=3*r*A0+j*B0+2*C0-t0
assert factor(F.subs(subs)-D*(2*v**2+j*v+3*r)+R*v**2)==0
print("last condition",factor(R))
delta=factor(discriminant(D,v))
print("discriminant",delta)
assert factor((10*r-1)*delta-27*r**2*(25*r-4)*(75*r-8)*R)==0
print("Every admissible common cubic has a repeated root.")
