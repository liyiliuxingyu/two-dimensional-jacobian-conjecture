"""Recompute G829--836, high term normalization and a direct n=2 test."""
import sympy as s
from solve34 import cubic

if not __debug__:
    raise RuntimeError("Enable assertions")
x,y,t,w,X,Q,c,L=s.symbols('x y t w X Q c L')
S=c+1/c


def jac(A,B,a,b):
    return s.diff(A,a)*s.diff(B,b)-s.diff(A,b)*s.diff(B,a)


def test_chart():
    W=X**2*(w-X-S)+X
    D=w**2-S*w+1
    assert s.cancel(jac(W,1/X,w,X)+1)==0
    Y=t**2*y+1/t
    assert s.cancel(jac(Y,t*D.subs(w,Y),t,y)+t**2*D.subs(w,Y))==0
    ww=x*Q**2-Q+S+1/Q
    ii=D.subs(w,ww)
    assert s.cancel(W.subs({w:ww,X:1/Q})-x)==0
    P=lambda a:x*Q**3-Q**2+a*Q+1
    assert s.cancel(Q**2*ii-P(c)*P(1/c))==0
    # Check the first jet at both ends without numeric limits.
    expr=W.subs(X,t*D).subs(w,Y)
    assert s.cancel(s.series(expr,t,0,1).removeO()-S+y)==0
    assert s.cancel(s.series(ww-Q*ii,Q,0,3).removeO()-(S-x)*Q**2)==0
    print("Volume, inverse, Jacobian and both limits checked.")


def test_odd():
    B=s.Symbol('B')
    G,C,E=[s.Function(n)(x) for n in ['G','C','E']]
    g=-3*B-1
    H=lambda a:3*B**2+2*B+a*x
    K=lambda a:-B**3-B**2-a*x*B+x**2
    P=lambda a:x*(L-B/x)**3-(L-B/x)**2+a*(L-B/x)+1
    for a in (c,1/c):
        assert s.expand(P(a)-x*L**3-g*L**2-H(a)*L/x-K(a)/x**2)==0
    U=x*L**2+G
    Vo=x**2*L**5+C*L**3+E*L/x**2
    R=x**2*s.diff(G,x)
    J=P(c)*P(1/c)
    A=s.expand(jac(U,Vo,x,L)-J)
    eq=[3*C-2*x*s.diff(C,x)+5*R-g**2-H(c)-H(1/c),
        5*E-2*x*s.diff(E,x)+3*C*R-H(c)*H(1/c)-g*(K(c)+K(1/c)),
        E*R-K(c)*K(1/c)]
    assert s.expand((A+A.subs(L,-L))/2-eq[0]*L**4-eq[1]*L**2/x**2-eq[2]/x**4)==0
    assert s.expand(A.coeff(L,5)+2*x*g)==0
    print("Even Jacobian coefficients, sign and L^5 checked.")


def test_top():
    n,r,j=s.symbols("n r j")
    a=3-4*n
    h=(15-5*r)/a
    assert s.cancel((5-8*n+3*h*r**2-15*r)*a+cubic(n,r))==0
    assert s.expand(cubic(n,1-2*n)+8*n*(3*n-1)*(5*n-2))==0
    print("Discriminant:",s.factor(s.discriminant(cubic(n,r),r)))
    T,G,B=s.symbols("T G B")
    u,v=T**2*c,T**2/c
    H=lambda z:3*B**2+2*T*B+z*x
    K=lambda z:-B**3-T*B**2-z*x*B+G*x**2
    g=-3*B-T
    A=H(u)*H(v)+g*(K(u)+K(v))
    D=K(u)*K(v)
    assert s.expand((A-H(0)**2-(u+v)*x*H(0)-T*G*x**2-
                     g*(2*K(0)-(u+v)*x*B)).subs(G,T**3))==0
    assert s.expand((D-K(0)**2+(u+v)*x*B*K(0)-T*G*x**2*B**2).subs(G,T**3))==0
    print("c1*c2=1 before relaxation and top cubic checked.")


test_chart()
test_odd()
test_top()

# Independently construct low-degree equations and solve them.
sg,j=s.symbols('S j')
M=s.Matrix([[3-2*j,0,5],[s.Rational(3,4),5-2*j,-s.Rational(3,2)],[0,s.Rational(1,4),s.Rational(1,16)]])
print(s.factor(M.det()))
C,E,R,B=s.symbols('C E R B')
g=-3*B-1
H=3*B**2+2*B
K=-B**3-B**2+x**2
T=s.Matrix([g**2+2*H+sg*x,H**2+sg*x*H+x**2+g*(2*K-sg*x*B),K**2-sg*x*B*K+x**2*B**2])

b=[-s.Rational(1,2),0]+list(s.symbols('b2:5'))
a3,a4=s.symbols('a3 a4')
P=[sum(u*x**i for i,u in enumerate(b)), -s.S(1)/2+sg*x, s.S(1)/16-sg*x/4,s.S(1)/4]
for h in range(2,5):
 # direct
 B0,C0,E0,R0=P
 q0=T.subs(B,B0)-s.Matrix([(3-2*h)*C0+5*R0,(5-2*h)*E0+3*C0*R0,E0*R0])
 rhs=s.Matrix([s.expand(a).coeff(x,h) for a in q0])
 print(h, 'rhs',rhs)
 A=M.subs(j,h)
 if h in [3,4]:
  v=A.T.nullspace()[0]
  assert s.factor(rhs.dot(v))==0
  A=A.col_join(s.Matrix([[1,0,0]]))
  rhs=rhs.col_join(s.Matrix([a3 if h==3 else a4]))
 vals=list(s.linsolve((A,rhs)))[0]
 print('solved',list(map(s.factor,vals)))
 for i in range(3):P[i+1]+=s.factor(vals[i])*x**h


# An independent direct elimination, without chart weights.
x,S=s.symbols('x S')
half=s.S(1)/2
def co(P):
    G=-3*P-1
    H=3*P**2+2*P
    K=-P**3-P**2+x**2
    return (G**2+2*H+S*x, H**2+S*x*H+x**2+G*(2*K-S*x*P), K**2-S*x*P*K+x**2*P**2)
def diag(P,d):
    return s.expand(d*P-2*x*s.diff(P,x))
def system(n):
    b=s.symbols("b2:"+str(n+1))
    c=s.symbols("c3:"+str(2*n+1))
    B=-half+sum(t*x**i for i,t in enumerate(b,2))
    C=-half+S*x+5*x*x+sum(t*x**i for i,t in enumerate(c,3))
    A1,A2,A3=co(B)
    R=s.expand((A1-diag(C,3))/5)
    E=sum(h*x**i/(5-2*i) for (i,),h in s.Poly(s.expand(A2-3*C*R),x).terms())
    z=s.Poly(s.expand(E*R-A3),x)
    return [h for (i,),h in z.terms() if h],list(b)+list(c)+[S]
if __name__=='__main__':
    eq,v=system(2)
    print(len(eq),v)

    basis=s.groebner(eq+[v[0]*x-1],x,*v,order='grevlex',domain=s.QQ)
    assert list(basis)==[1]
    print("n=2 saturation over QQ:",list(basis))
