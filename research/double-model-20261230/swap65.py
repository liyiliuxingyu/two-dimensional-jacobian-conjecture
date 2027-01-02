"""Symbolic checks for G3828--3833. Variables commute, and all arithmetic is exact."""
from sympy import symbols, cancel, diff
W,Q,b,h,c,m,l,z,x,y,d,e=symbols("W Q beta alpha c mu lam z x y d e")
initial=(W,Q,b,h)
def T(r,u,v):
    w,q,t,a=r
    return (u*w,v*q,u*v*t,u*v**2*a)
def E(r):
    w,q,t,a=r
    return (w*q**3-t*q**2-a*q,1/q,-a,-t)
def C(r,R):
    w,q,t,a=r
    return (w,q-R.subs(z,w),t,a-t*R.subs(z,0))
def check(label,s,t):
    assert all(cancel(u-v)==0 for u,v in zip(s,t)),label
    print("verified",label)
def det(r):
    u,v=r[:2]
    return cancel(diff(u,W)*diff(v,Q)-diff(u,Q)*diff(v,W))
check("E.E",E(E(initial)),initial)
assert cancel(det(E(initial))+Q)==0
R=c+d*z+e*z**2
check("T.E",E(T(initial,m,l)),T(E(initial),m*l**3,1/l))
check("T.C",C(T(initial,m,l),R),T(C(initial,R.subs(z,m*z)/l),m,l))
s=E(C(E(initial),c))
t=C(T(E(C(initial,1/c)),-c**3,-1/c**2),1/c)
check("E.Cconst.E",s,t)
check("constant closed form",s,(
    W*(1-c*Q)**3+b*c*(1-c*Q)*(2-c*Q)-h*c**2*(1-c*Q),
    Q/(1-c*Q),b-c*h,h))
assert cancel(det(s)-(1-c*Q))==0
f=W*Q**2-b*Q
S=Q*(f-h)
f1=f+S*R.subs(z,S)
q1=S/(f1-h)
s=E(C(E(initial),-R))
check("E.C.E=A",s,(f1/q1**2+(b+h*c)/q1,q1,b+h*c,h))
assert cancel(det(s)-(f1-h)/(f-h))==0
print("determinants: E, E.Cconst.E, A passed")
B,F=symbols('B F')
v=R.subs(z,W)
assert cancel((W*(Q-v)**2+2*B*(Q-v)+F)-
    (W*Q**2+2*(B-W*v)*Q+F-2*B*v+W*v**2))==0
assert cancel((F-2*B*v+W*v**2-(B-W*v)**2/W)-(F-B**2/W))==0
print("translation preserves the completed square remainder")
