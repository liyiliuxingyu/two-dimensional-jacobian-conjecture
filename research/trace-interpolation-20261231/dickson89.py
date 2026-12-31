"""Dickson identities and the cyclic/dihedral Laurent equations."""
import sympy as s
t,x,y=s.symbols("t x y")
P6=x**2+s.Rational(3,64)
Q6=x**4+9*x**2/8
P8=5*x**3-450*x**2+12825*x-111375
Q8=x**5-12150*x**3+850500*x**2-22416750*x+s.Rational(422364375,2)
C6=s.Rational(27,65536)
C8=s.Rational(1660753125,4)


a,b,v,z=s.symbols("a b v z")
def D(n,X,A):
    h,k=s.S(2),X
    for _ in range(2,n+1):
        h,k=k,s.expand(X*k-A*h)
    return k
def L(m,w):
    if m==4:return w**3+9*w/32
    return w**3-270*w**2-6075*w-s.Rational(91125,2)
def A(m,w):
    return -3*w/(4 if m==4 else 1)
for m,p,q,w,X in [(4,P6,Q6,y+s.Rational(3,8),x),(5,P8,Q8,y+15*x-585,x-45)]:
    assert s.expand(y**3-3*p*y-q-L(m,w)+D(m,X,A(m,w)))==0
    assert s.expand(D(m,a+b,a*b)-a**m-b**m)==0
    print(m,"Dickson normal form and addition identity passed")
sets=[
    (4,3,1+a*z+b*z**2-3*v**3*z**3/4,-s.Rational(3,4)+b*v*z+a*v**5*z**2+v**9*z**3),
    (5,2,1+a*z-3*v**4*z**2,-3+a*v*z+v**6*z**2),
    (5,3,1+a*z+b*v*z**2-3*v**6*z**3,-3+b*z+a*v**4*z**2+v**9*z**3)
]
for m,d,p,q in sets:
    w=-p*q/(3 if m==5 else s.Rational(3,4))
    assert w.subs(z,0)==1
    r=s.expand(z**(3*d)*L(m,w/z**d)-p**m-z**((6-m)*d)*q**m)
    assert r.coeff(z,0)==0
    eq=[r.coeff(z,i) for i in range(1,3*d-1)]
    lead=r.coeff(z,3*d-1)
    args=(a,v) if d==2 else (a,b,v)
    g=s.groebner(eq,*args,domain=s.QQ,order='grevlex')
    want=([v**6-s.Rational(3,16),a,b] if m==4 else
          ([v**4-3*v**2-9,a] if d==2 else [v**6-3*v**3-9,a,b]))
    assert list(g)==want and g.reduce(lead)[1]==0
    print(m,d,"equations",len(eq),"basis",list(g),"required nonzero remainder",g.reduce(lead)[1])
print("none of the three cases permits a nonzero leading term of T")
