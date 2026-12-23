"""G1655-1657. Compute the operators and the determinant from scratch."""
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

m,n,u,v,U,V,W,Z,w,t=s.symbols("m n u v U V W Z w t")
a=-m*w/2
b=(m**2-u)*w**2+m*n/6-v/3
c=m*w**2+n
d=u*w**3+v*w
A=1+a*t+b*t**2
Q=w+c*t+d*t**2
# Jacobian at the first two layers, t=1/s.
j=s.expand(A**4*((A-t*A.diff(t))*Q.diff(w)+t*A.diff(w)*Q.diff(t)))
assert [j.coeff(t,i) for i in range(3)]==[1,0,0]
Y=U/w+V/w**3+W/w**5+Z/w**7
L1=s.expand(a*Y+c*Y.diff(w))
L2=s.expand(b*Y+(d+a*c)*Y.diff(w)+c**2*Y.diff(w,2)/2)
l1,l4=[L1.coeff(w,-i) for i in (2,4)]
l2,l3,l5=[L2.coeff(w,-i) for i in (1,3,5)]
print("first layer",l1,l4,sep="\n")
print("second layer",l2,l3,l5,sep="\n")
n0=-7*m*V/(2*U)
assert s.cancel(l1.subs(n,n0))==0 and s.diff(l1,n)==-U
M,C=s.linear_eq_to_matrix([f.subs(n,n0) for f in (l2,l3)],(u,v))
D=3*U*W-5*V**2
assert s.cancel(M.det()+8*D/3)==0
u0,v0=map(s.factor,M.inv()*C)
print("determinant",M.det())
print("u,v",u0,v0,sep="\n")
ob=s.cancel((l4**2-V*l5).subs({n:n0,u:u0,v:v0}))
G=94*U**3*V*W*Z-363*U**3*W**3-114*U**2*V**3*Z+1251*U**2*V**2*W**2-1603*U*V**4*W+735*V**6
assert s.cancel(4*U**2*D*ob+m**2*G)==0
print("Cleared obstruction verified.")
# G1464: independent specialization. The determinant used in the proof is over Q.
p=23
h=[1,20,18,0,14,0,19,4]
y=[1]
for i in range(1,8):
    y.append(((h[7-i]*pow(4,-1,p)-sum(y[j]*y[i-j]for j in range(1,i)))*pow(2,-1,p))%p)
values=dict(zip((U,V,W,Z),y[4:],strict=True))
print("normalized square root mod 23",y)
for expr in (U,V,W,V*Z-W**2,D,G):
    assert expr.subs(values)%p!=0
print("All six expressions nonzero in the G1464 specialization.")
