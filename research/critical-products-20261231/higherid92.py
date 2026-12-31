"""G6021-G6025: independent identities with symbolic degrees over QQ."""
from sympy import symbols, Poly, expand, cancel, diff

u, b, c, k = symbols('u b c k')
X = u**4+b*u**2+c*u+k
Y = u**6
for j in range(5,-1,-1):
    Y += expand(X**3-Y**2).coeff(u,6+j)*u**j/2
A = -expand(X**3-Y**2).coeff(u,4)
T = expand(X**3+A*X-Y**2)
assert expand(T.coeff(u,5)-3*c*(4*k-b**2)/8)==0 and Poly(T,u).degree()==5
D = u**2+b/2
for p in (X-D**2-c*u, Y-D**3-3*c*u*D/2-3*c**2/8, A-3*b*c**2/8,
          T+c**3*(8*u**3+12*b*u+9*c)/64):
    assert expand(p.subs(k,b**2/4))==0
print("quartic-sextic elimination and entire family OK")

w,q,M,H,n = symbols("w q M H n")
Q=q*(q-1)
D=(1-w)*((2*q-1)**2-w)
E=M*(M-1)*(1-w)-Q
J=w*E
B=M*(2*E+(q-M)*(2*M-1)*(1-w))
A2=J*D
A1=(B-diff(J,w))*D+J*diff(D,w)/2
A0=diff(B,w)*D/2-B*diff(D,w)/4+M**2*Q*D

# Compute l' by implicit differentiation of H, bypassing the symmetric sums.
l=M*(q-H)/(w*(M-H))
Hp=H*(H-1)/((1-w)*(2*H-1))
ld=diff(l,w)+diff(l,H)*Hp
expr=cancel(A2*(ld+l**2)-A1*l-A0)
num,den=expr.as_numer_denom()
law=Poly((1-w)*H*(H-1)-Q,H,domain='QQ(q,M,w)')
assert Poly(num,H,domain=law.domain).rem(law).is_zero
assert Poly(den,H,domain=law.domain).gcd(law).degree()==0
assert A2.subs(w,0)==0
a2,a1,a0=[Poly(expr,w) for expr in (A2,A1,A0)]
assert [x.degree() for x in (a2,a1,a0)]==[4,3,2]
lead=a2.LC()*n*(n-1)-a1.LC()*n-a0.LC()
assert cancel(lead+M*(M-1)*(n-q)*(n-q+(M-q)/(M-1)))==0
assert cancel(a1.LC()/a2.LC()-(2*q-1-(M-q)/(M-1)))==0
print("second order operator verified modulo the quadratic, degrees 4,3,2")
print("indicial roots at infinity q and q-(M-q)/(M-1) OK")
