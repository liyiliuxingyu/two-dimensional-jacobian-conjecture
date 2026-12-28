"""Polynomial and localization identities, independent of any conjectural solution."""
import sympy as s

L,w,x,y,t,delta,eta,alpha,beta,T,Z=s.symbols("L w x y t delta eta alpha beta T Z")
P,Q,B,C,E,S,h,z,v,lam,P1,Q1,E1,S1,h1=s.symbols("P Q B C E S h z v lam P1 Q1 E1 S1 h1")
N=0


def check(expr):
    global N
    assert s.cancel(expr)==0
    N+=1


Dq=y-Q
V=Dq+h
U=x-P-S*Dq
D=w*U**2+E*U*V-Dq*V**2
Y=Q+E*L+w*L**2
X=P+(h+E*S)*L+(E+w*S)*L**2+w*L**3
dY=Y-Q
W=dY+h
M=X-P-S*dY
sub={x:X,y:Y}


def dw(f):
    return f.diff(w)+sum(i*f.diff(a) for a,i in ((P,P1),(Q,Q1),(E,E1),(S,S1),(h,h1)))


XL,YL=X.diff(L),Y.diff(L)
J=XL*dw(Y)-YL*dw(X)
check(M-L*W)
check(D.subs(sub))
check((w*L)**2+E*w*L-w*dY)
check(w*L*W-w*M)
check((w*L+E)*M-dY*W)
check(XL-(L+S)*YL-W)
check((dw(U)-L*dw(V)).subs(sub)+dw(X)-(L+S)*dw(Y))
check(dw(D).subs(sub)-W*J)
check(D.diff(x).subs(sub)-W*YL)
check(D.diff(y).subs(sub)+W*XL)
check((M-w*L*(h-delta)/w-(w*L)**2*(E-eta)/w**2)-
      (w*L**3+eta*L**2+delta*L))
check((w*L**3+eta*L**2+delta*L+beta+alpha*T).subs(
    {L:1/T,w:T**3*Z-eta*T-delta*T**2-beta*T**3-alpha*T**4})-Z)
check(E**2-4*w*(B-E*(C-E)/w)+4*(w*B-C*E+3*E**2/4))
print("implicit equation, two charts, three partial derivatives",N)

check(D.subs({x:P+t*P1,y:Q+t*Q1}).diff(t).subs(t,0)
      +h*((h+E*S)*Q1-E*P1))
node={L:-E/w,h:0}
a0=(E*S*Q1-E*P1)
K=E**2*Q1/w-a0
check(X.subs(node)-P)
check(Y.subs(node)-Q)
check((XL*Q1-YL*P1).subs(node)-K)
check(J.subs(node)-K+E**2*h1/w)
print("including diagonal and fixed point",N)

# Low coefficients in the original four differential equations.
B1,B2,C2,C3,E2,E3,Q2=s.symbols("B1 B2 C2 C3 E2 E3 Q2")
b=delta+w*B1+w**2*B2
c=eta+w**2*C2+w**3*C3
e=eta+w**2*E2+w**3*E3
p=P+w*P1
q=Q+w*Q1+w**2*Q2
j=(b+2*c*L+3*w*L**2)*(q+e*L+w*L**2).diff(w)
j-=(p+b*L+c*L**2+w*L**3).diff(w)*(e+2*w*L)
j=s.Poly(j,L,w)
for i,k,expr in [(3,2,5*E2-2*C2),(3,3,8*E3-4*C3),
                 (2,2,-3*B2+6*Q2+6*eta*E3-3*eta*C3),
                 (1,1,2*delta*E2+4*eta*Q2-2*P1-2*eta*B2),
                 (0,0,delta*Q1-eta*P1)]:
    check(j.nth(i,k)-expr)
print("including low coefficients",N)
