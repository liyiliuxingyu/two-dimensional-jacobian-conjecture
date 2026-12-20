from sympy import *
x,y,t,u,v,w,r,s,k,a,b,c,z,h,q,A=symbols("x y t u v w r s k a b c z h q A")
X=t**4-4*x*t**2+4*y*t-x**2+u*t**3+v*x*t+w*y+r*t**2+s*x+k*t
Y=t**3-3*x*t+2*y+a*t**2+b*x+c*t
D=y**2-x**3-A*x-t
J=(X.diff(x)-(3*x*x+A)*X.diff(t))*(Y.diff(y)+2*y*Y.diff(t))
J-=(X.diff(y)+2*y*X.diff(t))*(Y.diff(x)-(3*x*x+A)*Y.diff(t))
J=rem(J.expand(),D,y).expand()
alpha=2*(-8*a-4*b+9*u+3*v)
beta=-2*(-2*a*v+3*b*u+4*c-6*r-3*s)
tail=Poly(J-alpha*t**3*y-4*(A+3*x*x)*t**3-(beta-36*x)*t**2*y-
          (28+(8*a-6*u+3*w)*(A+3*x*x))*t**2,t,y,x)
maxdeg={(1,1):1,(1,0):3,(0,1):2,(0,0):3}
assert all(i<=maxdeg[j,l] for (j,l,i),_ in tail.terms())
print("G162c",factor(X.subs({t:1,x:z*z,y:z**3,u:0,v:0,w:0,r:0,s:0,k:0})),
      factor(Y.subs({t:1,x:z*z,y:z**3,a:0,b:0,c:0})))
print("G162d tail bounds",maxdeg)

# Use J before imposing the equations alpha=0 and beta=0.
X,Y=[f.subs(t,y*y-x**3-A*x).expand() for f in (X,Y)]
J2=(X.diff(x)*Y.diff(y)-X.diff(y)*Y.diff(x)).expand()
assert expand(J2-J.subs(t,y*y-x**3-A*x))==0
d=symbols("d")
for i,j,L,e,conditions in [
 (-1,-2,14,alpha+12*z**2,{}),
 (0,-1,6,4*(A+3*z**2),{a:solve(alpha,a)[0]}),
 (1,-2,10,beta+12*z**2,{a:solve(alpha,a)[0],A:0}),
 (1,-1,4,12*z**2-36*z+28,{a:solve(alpha,a)[0],A:0,c:solve(beta,c)[0]})]:
    rules=[(c,conditions.get(c,c)),(a,conditions.get(a,a)),(A,conditions.get(A,A))]
    poly=Poly(expand(d**L*J2.subs(rules).subs({x:d**i*z,y:d**j})),d)
    assert expand(poly.nth(0)-e.subs(rules))==0
    print((i,j,L),factor(poly.nth(0)))
assert discriminant(12*z**2-36*z+28,z)==-48
for m in (7,9):
    gaps=[i for i in range(3*m+4) if not any(i>=m*j and (i-m*j)%4==0 for j in range(4))]
    print("gaps",m,gaps)
    assert len(gaps)==3*(m-1)//2<16
