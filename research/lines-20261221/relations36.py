"""Rational identities in G931--936 and local projection in G942."""
from sympy import symbols, Function, diff, cancel, expand, simplify, binomial
from sympy import Rational as Q

w,q,v,m,x,y,z,b,k=symbols("w q v m x y z b k",nonzero=True)
p=2*m-1
P,phi,J=[Function(s)(w) for s in ("P","phi","J")]
dd=lambda a:diff(a,w)
def check(f):
    assert cancel(f)==0
op=lambda f:P*dd(f)-(p*dd(P)/2+(m+1)*P/w)*f
check(op(phi**2*dd(P)/P)-(phi**2*dd(dd(P))+(2*phi*dd(phi)-(m+1)*phi**2/w)*dd(P)
                       -(p+2)/2*phi**2*dd(P)**2/P))
M=(dd(phi)-(m+1)*phi/w)/(2*m)
h=-phi*dd(P)/(2*P)+M
S=op(J)+b-p*op(phi**2*dd(P)/P)/4
G=2*m*P*(h**2-z/p)-2*S/p
G0=(-phi**2*dd(P)**2/(4*P)+phi**2*dd(dd(P))/2+
    (m+1)*phi**2*dd(P)/(2*w)+2*m*(M**2-z/p)*P-2*(op(J)+b)/p)
check(G-G0)
s=Function("s")(w)
lin=(phi**2*(dd(dd(s))+(m+1)*dd(s)/w)+2*J*dd(s)
     +(2*m*M**2-2*m*z/p-2*(dd(J)-(m+1)*J/w)/p)*s)
check((G0+2*b/p).subs(P,s*s).doit()-s*lin)
print("G933, G934 pole cancellation and square root equation: exact")
j3=-p*(4*m**3+7*m**2+1)/(4*m*(2*m*m+2*m-3))
xi=-(2*m**3-m*m-8*m+1)/(2*m*(2*m*m+2*m-3))
D2=(v-m-1)*(v-xi)
D1=(2*v*(v+m)+m-1)*x+2*(v+(m-1)/p)*y
D0=v*((v+Q(1,2))*x*x+2*z)
JJ=j3*w**3+y*w*w+(z-p*x*x/4)*w
qphi=w*(w+x)
rhs=(lin.subs({J:JJ,phi:qphi,s:w**v}).doit()/w**v)
check(expand(rhs)-(D2*w*w+D1*w+D0))
print("G935, G936 recurrence multipliers: exact")
assert xi.subs(m,2)==Q(1,12)
check(xi+Q(1,2)-(3*m*m+5*m-1)/(2*m*(2*m*m+2*m-3)))
check((2*m**3-m*m-8*m+1).subs(m,x+3)-(2*x**3+17*x**2+40*x+22))
print("No second integral exponent: polynomial checks")
for n in range(2,18):
    rr=expand(((v+x)**2-z)**n)
    check(rr.coeff(v,2*n-2)-n*((2*n-1)*x*x-z))
    check(rr.coeff(v,2*n-3)-2*n*(n-1)*x*((2*n-1)*x*x/3-z))
    def moment(j):
        return sum((-1)**(n-i)*binomial(n,i)/(2*(i+j)+1) for i in range(n+1))
    assert moment(0)!=0
    check(moment(1)/moment(0)-Q(1,2*n+3))
    check(moment(2)/moment(0)-Q(3,(2*n+3)*(2*n+5)))
print("G932 and fixed endpoints, m=2..17")
Lam=(m+1)/w
C=Function("C")(w)
grad=lambda a:dd(a)-(Lam+m*dd(P)/P)*a
alpha=2*(m+1)/3
Bstar=phi**3*dd(P)**2/(12*P)
Fstar=(phi**2*M/2-Lam*phi**3/6)*dd(P)-phi**3*dd(dd(P))/6+phi*C/2
nK=h*(p*P*h**2/3-z*P-(C-P*h**2))
H0=(alpha*M**3-z*M)*P+(-(m+1)*phi*M**2+z*phi/2)*dd(P)-M*C
check(nK-grad(Bstar)-H0-dd(P)*Fstar/P)
check(nK-grad(Bstar)+grad(Fstar/m)-H0-(dd(Fstar)-Lam*Fstar)/m)
nu=dd(P)/(2*P)
Ds=2*m*(M*M-z/p)-2*(dd(J)-Lam*J)/p
g=phi**2*(dd(nu)+nu*nu+Lam*nu)+2*J*nu+Ds
check(g-G0.subs(b,0)/P)
FF=Fstar.subs(C,P*(g+h*h))/P
check(FF-phi*M*M/2-phi**3*nu**2/6-2*phi*J*nu/3-phi*Ds/3-phi*g/6)
check((6*m*Bstar/P-6*FF)-(-3*phi*M*M-2*phi*Ds+p*phi**3*nu**2-4*phi*J*nu-phi*g))
K=Function("K")(w)
Ys=6*m*K/P
check(dd(Ys)-(Lam+2*(m-1)*nu)*Ys-6*m*grad(K)/P)
print("G940 to G942: cubic term (m=2..17), rational regularization and projection exact")
ys=-(2*(m+1)*(2*m+1)+m-1)/(2*(m+1+(m-1)/p))
zs=-(2*m+3)/4
for f in (D1,D0):check(f.subs({v:m+1,y:x*ys,z:x*x*zs}))
print("G944: degenerate direction exact")
