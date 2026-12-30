"""Vertical derivative intersection lengths on the quartic critical curve.
The tests below build ideals containing the critical equation, not Keller pairs.
"""
from sympy import symbols, expand, diff, cancel, Poly, QQ, Rational as R
from sympy import resultant, gcd, rem
w,X,b,A,D,G,h,r,k,l,F,B,v,p,e,Y,c=symbols("w X b A D G h r k l F B v p e Y c")
J=w*X**4-4*X**2+16*c
V=A*X**2-2*D*X+G
U=h*X**3+r*X**2+k*X+l
M=expand(2*V*diff(U,X)-3*diff(V,X)*U)
assert Poly(M,X).degree()==3
P=A**2*k+2*A*D*r+3*h*D**2
assert expand(resultant(A*X-D,diff(U,X),X)-P)==0
assert expand(P-(k+2*r*B+3*h*B**2)*A**2).subs(D,A*B).expand()==0
MC=-2*A*v*Y**3+(6*h*F-4*A*p)*Y**2+(4*F*v-6*A*e)*Y+2*F*p
eq={D:A*B,G:F+A*B**2,X:Y+B}
ce={v:r+3*h*B,p:k+2*r*B+3*h*B**2,e:l+k*B+r*B**2+h*B**3}
assert expand(M.subs(eq)-MC.subs(ce))==0
q,z=symbols("q z")
x=2+z-4*q
T=z+q
coeff=-4/x+12/(x+T)-12/(x+2*T)+4/(x+3*T)
assert cancel(coeff+24*T**3/(x*(x+T)*(x+2*T)*(x+3*T)))==0
print("generic determinant, centered cubic and third difference: exact")

def critical(Q):
    y=cancel(Q.subs({w:b**2-b**4,X:2/b}))
    return Poly(y,b,domain=QQ)

def check(u,z):
    # w0=u(4-u)/16, B divisible by w(w-w0). c=1.
    # Off w=0,w0 the first equation gives X=B, the second gives J(w,B)=0.
    # At w0 the second gives w0 X^2=u, so w0 J=0 modulo that equation.
    w0=u*(4-u)/16
    C=w-w0
    B0=0*w if z==0 else w**(z-1)*C
    Vx=w*C*(X-B0)
    p0=-u*J.subs({X:B0,c:1})/16
    Ux=expand(w*(X**2-B0**2)+p0)
    assert expand(Ux.subs(w,w0)-(w0*X**2-u))==0
    assert rem(J.subs({w:w0,c:1}),Ux.subs(w,w0),X)==0
    assert p0.subs(w,0)!=0 and p0.subs(w,w0)!=0
    elim=cancel(resultant(Vx,Ux,X)/w**2)
    assert expand(elim-C**2*p0)==0
    m=Poly(elim,w,domain=QQ).degree()
    length=gcd(critical(Vx),critical(Ux)).degree()
    assert length==m==Poly(p0,w).degree()+2
    return m
for u in [R(1),R(2),R(3),R(5)]:
    print("u",u,"lengths",[check(u,z) for z in [0,2,3,5,9]])
print("u=2 uses the ramified value w=1/4. All omitted double contributions restored.")
# In the absence of the ideal containment, the same degree formula can fail.
Vx=w*(w-R(1,4))*X
Ux=w*X**2-1
assert gcd(critical(Vx),critical(Ux)).degree()==0
assert Poly(cancel(resultant(Vx,Ux,X)/w**2),w).degree()==2
print("without J in the ideal: degree 2 vs length 0")
