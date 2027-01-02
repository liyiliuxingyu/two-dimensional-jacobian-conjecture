"""Reverse transformation, in rational functions, independently of the Lean derivations."""
import sympy as s
t,y,c,w,S,B,d,p,D,f,v,u,e,Y,m,z=s.symbols("t y c w S B d p D f v u e Y m z")
def check(a):
    assert s.cancel(a)==0,a

def jac(F,G,x,y):
    return F.diff(x)*G.diff(y)-F.diff(y)*G.diff(x)

Z=1+t*t*y
r=1/c+t*t*Z
g=c*Z**2+y
W=-r**2*g
s0=t/r
L=w*S**4-S**2+c
T=S/L
R=L**2/c*(w*S**2-1-w*L)
check(1+g*t*t-c*r*Z)
check((1/L-1/c-T**2)/T**4-R)
check(L.subs({w:W,S:s0})-1/r)
check(jac(W,s0,t,y)-r)
check(jac(T,R,w,S)-L)
check(r.subs({t:T,y:R})-1/L)
check(g.subs({t:T,y:R})+w*L**2)
print("Two rational substitutions, inverse coordinates, determinants and unit factor checked.")
M=2*t-r*B
P=-4+W*d
ell=-4*c*Z-g*(r*d-4*t*B+r*B**2)
check((M/r)*(P+W*(M/r)**2)-M*ell)
check(W*(M/r)**2+g*M**2)
check((f+Y**2)*(p+3*w*Y**2+2*w*v*Y)-
      2*w*Y*(e+(v+w*u)*Y**2+D*Y+Y**3)-
      16*(w*((Y+B)/2)**4-((Y+B)/2)**2+c)-
      ((f*p-w*B**4+4*B**2-16*c)
      +(p-2*w*D+3*w*f-6*w*B**2+4)*Y**2
      +2*(w*f*v-w*e-2*w*B**3+4*B)*Y
      -2*w*(w*u+2*B)*Y**3))
print("Cleared odd piece and all coefficients of the Jacobian error checked.")
arc={t:1/z,y:-z**2-z**4/c,B:0}
for F,a in zip([r,W,-g*M**2,M*ell],[0,0,4,8*z]):
    check(F.subs(arc)-a)
b=s.symbols("b")
q=b**2-c*b**4
check(L.subs({S:1/b,w:q}))
check(q*(2/b-B)**2-q*(-2/b-B)**2+8*q*B/b)
print("Arc and two opposite points on the missing divisor checked.")
