"""G166. All identities are over the rationals. No numerical root choices."""
from sympy import *
x,t,y,z,w,A,B,C,a,b,d,e,f,g,i,j=symbols("x t y z w A B C a b d e f g i j")
F=x**3*t+A*x**2+B*x+C
X=t**3-51*t**2*x-216*t*y+219*t*x**2+2808*x*y+5239*x**3+d*t**2+e*t*x+f*x**2+g*y+i*t+j*x
Y=t**2-34*t*x-144*y-143*x**2+a*t+b*x
def br(u,v):
    return X.diff(u)*Y.diff(v)-X.diff(v)*Y.diff(u)
J=rem(expand(2*y*br(x,t)+F.diff(t)*br(x,y)-F.diff(x)*br(t,y)),y**2-F,y).expand()

O=1+6*z+13*z**2
r,l,m=symbols("r l m")
test=expand((1+z+r*z**2)*(1-2*z+l*z**2)**2-(1-z+m*z**2)**3)
polys=[test.coeff(z,n) for n in range(2,5)]
gb=groebner(polys,r,l,m,domain=QQ)
print("G166 top equations",gb)
for term in [36*r-13,36*l-31,36*m+11]:
    assert gb.reduce(term)[1]==0
P=O**2*(1-12*z+31*z**2)
Q=O*(1-6*z-11*z**2)
assert gcd(O,Q.diff(z))==gcd(O,P.diff(z,2))==1
assert expand((P**2-Q**3)).coeff(z,5)!=0
print("P,Q",P.expand(),Q.expand())
assert discriminant(O,z)!=0

alpha=-102*a-6*b+136*d+4*e
beta=-648*a+864*d+6*g
assert expand(J.coeff(t,2)-alpha*y-beta*x**2+8640*x**3)==0
assert degree(J,t)==2
ch={g:108*a-144*d,e:(51*a+3*b-68*d)/2}
N=expand(cancel(J.subs(ch).subs(t,(y*y-A*x*x-B*x-C)/x**3))*x**3)
K=2*a*ch[e]-4*b*d+68*i+4*j

assert not any(denom(val).has(x,y) for val in N.as_ordered_terms())
assert expand(N.coeff(x,0)-(y**2-C)*(5184*C+K*y-8640*y**2))==0

def part(expr,n):
    # Simplify at the two nonzero roots of O; orders through two.
    f=cancel(w**n*expr.subs({t:1/w,x:z**2/w,y:(z**3+A*w**2*z/2)/w**2}))
    return expand(f)
def pair(h):
    r=rem(expand(h),O,z)
    return [r.coeff(z,k) for k in range(2)]

def check_expansion():
    w2=z**3+A*w**2*z/2
    diff=expand(w2**2-(z**6+A*z**4*w**2+B*z**2*w**3+C*w**4))
    assert all(diff.coeff(w,k)==0 for k in range(3))
check_expansion()
Xw=part(X.subs(ch),3)
Yw=part(Y,2)
assert expand(Xw.coeff(w,0)-P)==expand(Yw.coeff(w,0)-Q)==0
R=Xw.coeff(w,1)
S=Yw.coeff(w,1)
def linear_system(polys,indices):
    mat,rhs=linear_eq_to_matrix(polys,*indices)
    assert mat.det().is_nonzero
    return dict(zip(indices,[expand(p) for p in mat.inv()*rhs]))
vars1=linear_system(pair(R),[b,f])
eq=2*Xw.coeff(w,2)*Q.diff(z)**2-2*R.diff(z)*S*Q.diff(z)+P.diff(z,2)*S**2
vars2=linear_system(pair(z*eq.subs(vars1)),[i,j])
rule={**vars1,**vars2}
N1=expand(N.subs(rule))
K1=expand(K.subs(rule))
A0=a*a/400-10
C0=-Rational(5,3)
assert not N1.has(d)
N2=expand(N1.subs({A:A0,C:C0}))
p1=expand(N2.coeff(x,1).subs(y,1))
print("linear term",p1)
B0=linear_system([p1],[B])[B]
F0=expand(N2.subs(B,B0))
print("blowups",rule)
assert expand(K1-108*(-400*A+a**2)/25)==0
assert expand(N2.subs(x,0)+8640*(y**2-C0)*(y-1)**2)==0
assert B0==-a/2
assert F0.diff(y,2).subs({x:0,y:1})==-46080
v=1+a*x/10
assert expand(F0.diff(y).subs(y,v)).coeff(x,1)==0
h=expand(F0.subs(y,v))
p2,p3=[factor(h.coeff(x,n)) for n in [2,3]]
print("critical coefficients",p2,p3)
assert expand(p2+288*(3*a**2-1600)/5)==0
assert expand(p3+54*a*(a**2-320)/5)==0
assert gcd(p2,p3)==1
for k in [13,15]:
    minima=[min(8*i+k*j for i in range(6) for j in range(6)
                if (8*i+k*j)%6==r) for r in range(6)]
    gaps=(sum(minima)-15)//6
    print("semigroup",6,8,k,"minima",minima,"gaps",gaps)
    assert gaps<17
print("PASS G166 identities and gap counts")
