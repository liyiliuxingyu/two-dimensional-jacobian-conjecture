"""Exact identities, integer positivity certificate, and short truncations."""
from fractions import Fraction as F
from math import comb
from sympy import Poly, cancel, diff, expand, symbols

q,d,z=symbols("q d z")
M=q+d
a=q/(q-1)
Z=(q+(q-1)*z)/(1-z)
C=(2*q-1)**2/(q*(q-1))
w=C*z/((1+a*z)*(1+z/a))
x=d/(2*q+d-1)
al=d/(q+d-1)
nu=al+(q-1)*x
gm=q-nu
assert cancel((1-w)*Z*(Z-1)-q*(q-1))==0
assert cancel(diff(w,z)/w**2-(1-z*z)/(C*z*z))==0
# (g / w^q)' / (g / w^q)
l=M*(q-Z)/(w*(M-Z))
log=-q/z+a*al/(1+a*z)-gm/(x-z)
assert cancel((l-q/w)*diff(w,z)-log)==0
print("rational change, residue factor, logarithmic derivative: exact")
H=2*q+d-1
L=q+d-1
S=H*L
D=d*q*(q+d)
assert cancel(nu-D/S)==0
k=a*x
upper=(nu*(nu-1)/(q*(q+1))-x**2
       +al*k*((q-1)*x*x/(2-nu)-(1-nu)/q)
       +al*(1-al)*k*k/2*((q-1)*(q-2)*x*x/((2-nu)*(3-nu))-1))
p=Poly(cancel(-upper*2*(q-1)*(q+1)*S**2*(2*S-D)*(3*S-D)/d),q,d)
assert p.degree(q)==8 and p.degree(d)==7
print("P(2,1), P(3,2), P(15,3):",*(p.eval({q:i,d:j}) for i,j in [(2,1),(3,2),(15,3)]))

# Certificate for q >= 2, 1 <= d <= 5/2:
# 128 (1+v)^7 P(2+u,(5+2v)/(2+2v)).
cert=[[0]*8 for i in range(9)]
last=[0]*9
for (i,j),c in p.terms():
    c=int(c)
    for t in range(i+1):
        last[t]+=c*comb(i,t)*15**(i-t)*3**j
        v0=c*comb(i,t)*2**(i-t)*2**(7-j)
        for l in range(j+1):
            for m in range(8-j):
                cert[t][l+m]+=v0*comb(j,l)*2**l*5**(j-l)*comb(7-j,m)
assert min(min(row) for row in cert)>0 and min(last)>0
print("rows indexed by increasing u; columns by increasing v")
for row in cert:
    print(*row)
print("P(15+u,3):",*last)
def binom(t,n):
    if n<0:
        return F(0)
    c=F(1)
    for i in range(n):
        c*=F(t-i,i+1)
    return c
def coefficient(q,d):
    a=F(q,q-1)
    x=F(d,2*q+d-1)
    alpha=F(d,q+d-1)
    gamma=q-alpha-(q-1)*x
    return sum((-a*x)**j*binom(alpha,j)*
               (binom(gamma,q+1-j)-x*x*binom(gamma,q-1-j)) for j in range(q+2))
for i in range(2,15):
    t=coefficient(i,3)
    assert (t==0)==(i==2)
    print("F(%d,3) ="%i,t)
print("true polynomial identities and specified integer cases only")
