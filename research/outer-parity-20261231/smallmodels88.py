"""Near-minimal positive intersections for the two explicit exceptional models."""
import sympy as s
t,x,y=s.symbols("t x y")
P6=x**2+s.Rational(3,64)
Q6=x**4+9*x**2/8
P8=5*x**3-450*x**2+12825*x-111375
Q8=x**5-12150*x**3+850500*x**2-22416750*x+s.Rational(422364375,2)
C6=s.Rational(27,65536)
C8=s.Rational(1660753125,4)
def group():
    yield 4,s.Rational(1,4),0,x,s.Rational(3,4),-s.Rational(3,256),-s.Rational(27,2048)
    for e in (s.sqrt(3),-s.sqrt(3)):
        yield 4,s.Rational(1,2),e/4,x+e/12,s.Rational(1,2),-s.Rational(1,192),-(32*e*x+39)/2304
    yield 5,4,52,5*x-171,x-27,-81,-729*(10*x-329)/2

for p,q,c in [(P6,Q6,C6),(P8,Q8,C8)]:
    F=y**3-3*p*y-q
    I=s.groebner([F.diff(x),F.diff(y)],y,x,domain=s.QQ)
    assert I.reduce(F**2-c)[1]==0
    print("critical values squared",c)
for eta in (s.sqrt(3),-s.sqrt(3)):
    a0=(1+eta)/4
    H0=1-a0
    J0=x**3-3*a0*x*H0**2-x*H0**3
    R0=s.resultant(J0,x**2-4*a0**3,x)
    assert s.simplify(s.discriminant(J0,x))!=0 and s.simplify(R0)!=0
    Z=t**3-3*a0*t
    Y=Z*t+H0*(t*t-2*a0)
    V=s.expand(Y**3-3*P6.subs(x,Z)*Y-Q6.subs(x,Z))
    assert V==-3*eta/256
print("both original F6 levels: branch and node checks passed")
for m,a,D,L,H,A,B in group():
    p,q,c=(P6,Q6,C6) if m==4 else (P8,Q8,C8)
    X=t**3-3*a*t+D
    Y=s.expand((L*t+H*(t*t-2*a)).subs(x,X))
    F=y**3-3*p*y-q
    T=s.expand(F.subs({x:X,y:Y}))
    assert s.expand(T-3*A*Y-B.subs(x,X))==0 and s.degree(T,t)==m
    J=s.expand(L**3-3*a*L*H**2-(x-D)*H**3)
    assert s.degree(J,x)==m-1 and s.discriminant(J,x)!=0
    def gcd(r,b):
        return s.Poly(r,t,extension=s.sqrt(3)).gcd(s.Poly(b,t,extension=s.sqrt(3))).degree()
    N=s.expand(T**2-c)
    assert gcd(X.diff(t),Y.diff(t))==0
    assert gcd(N,N.diff(t))==0 and gcd(N,J.subs(x,X))==0
    assert s.resultant(J,(x-D)**2-4*a**3,x)!=0
    print("m, D, deg(T), disc(J)",m,D,s.degree(T,t),s.discriminant(J,x))
    if m==4:
        pairs=[]
        for _,aa,d,l,h,a0,b0 in list(group())[:3]:
            if D==d:
                continue
            JJ=l**3-3*aa*l*h**2-(x-d)*h**3
            Z=s.expand(T-3*a0*Y-b0.subs(x,X))
            assert s.degree(Z,t)==(4 if A!=a0 else 3)
            assert gcd(Z,Z.diff(t))==gcd(Z,J.subs(x,X))==gcd(Z,JJ.subs(x,X))==0
            assert gcd(Z,N)==0
            pairs.append(Z)
        assert gcd(*pairs)==0
        print("intersections with other two",[s.degree(w,t) for w in pairs])
print("all checks of simple crossings and disjoint node sets passed")

# Recompute all possible parameters for d=1 by comparing coefficients.
x,a,b,c,h,g,r=s.symbols('x a b c h g r')
def pq(a,x,d,L,H):
    u=x-d
    return ((a*L**2+u*L*H+a**2*H**2).expand(),(u*L**3+6*a**2*L**2*H+3*a*u*L*H**2+(u**2-2*a**3)*H**3).expand())

b=5
r=-450
D=(3*a*b+b**3+3*g)/2
c=r-a**2-a*b**2+b*(3*a*b+b**3+g)/2
P,Q=pq(a,x,D,b*x+c,x+g)
P0=5*x**3-450*x**2+12825*x-111375
Q0=x**5-12150*x**3+850500*x**2-22416750*x+s.Rational(422364375,2)
eqs=[(P-P0).coeff(x,i) for i in (1,0)]+[(Q-Q0).coeff(x,i) for i in (3,2)]
E=[4*j for j in eqs]
R=[s.Poly(s.resultant(E[0],E[j],g),a,domain=s.QQ) for j in (2,3)]
assert s.gcd(*R).monic().as_expr()==s.expand((a-4)*(a*a-5*a-5))
G=s.groebner([E[j] for j in (0,2,3)],g,a,domain=s.QQ)
assert [p.as_expr() for p in G.polys]==[g+3*a+15,s.expand((a-4)*(a*a-5*a-5))]
assert G.reduce(eqs[1])[1]==9*a*a-45*a-45
print("F8 free constant in P: resultant gcd",s.factor(s.gcd(*R).as_expr()))
print("F8 nonzero difference at a=4:",eqs[1].subs({a:4,g:-27}))
b=s.Symbol('b')
P,Q=pq(a,x,3*b,x+b,1-a)
assert s.expand((P-P6).coeff(x,1)-2*b*(2*a-1))==0
assert s.expand((Q-Q6).coeff(x,2).subs(b,0)+(4*a-1)*(8*a*a-4*a-1)/8)==0
assert s.expand((P-P6).subs(b,0)-(8*a*a-12*a+3)*(8*a*a-4*a-1)/64)==0
assert s.expand((Q-Q6).coeff(x,2).subs(a,s.Rational(1,2))+6*b*b-s.Rational(1,8))==0
print("F6 free constant in P: a=1/4 or a=1/2 and b^2=1/48")
