from sympy import Rational as Q, symbols, sqrt, simplify, expand, factor, Poly, discriminant, resultant
x,y,u=symbols("x y u")
r=sqrt(2)
def pair(a,b):
    c=1-a
    X=u**3-3*a*u+3*b
    Y=expand((X+b)*u+c*(u**2-2*a))
    P=expand(a*(x+b)**2+(x-3*b)*(x+b)*c+a**2*c**2)
    q=expand((x-3*b)*(x+b)**3+6*a**2*(x+b)**2*c+3*a*(x-3*b)*(x+b)*c**2+((x-3*b)**2-2*a**3)*c**3)
    F=y**3-3*P*y-q
    assert expand(F.subs({x:X,y:Y}))==0
    J=expand((x+b)**3-3*a*(x+b)*c**2-(x-3*b)*c**3)
    A=expand(4*a**3-(x-3*b)**2)
    assert expand(4*P**3-q**2-A*J**2)==0
    assert P==x**2+Q(49,1296)
    assert q==x**4+Q(119,108)*x**2+(
        Q(343,23328) if b==0 else -Q(16,81)*b*x-Q(1019,69984))
    assert discriminant(J,x)!=0 and resultant(A,J,x)!=0
    assert discriminant(A,x)!=0 and Poly(J,x).degree()==3
    print("XY",X,Y,"P",P,"Q",q,"J",J)
    print("disc","J",factor(discriminant(J,x)),"res",factor(resultant(A,J,x)))
    return X,Y,F,J,A
curves=[pair(Q(-1,6),0),pair(Q(1,2),r/9),pair(Q(1,2),-r/9)]
xs=set()
for i,(_,_,F,J,A) in enumerate(curves):
    for j,(_,_,G,K,B) in enumerate(curves):
        if i<=j:continue
        h=Poly(expand(F-G),x,extension=r)
        assert h.degree()==1
        v=expand(-h.nth(0)/h.nth(1))
        g=expand(F.subs(x,v))
        xs.add(v)
        assert simplify(discriminant(g,y))==(
            -Q(49,6561) if j==0 else Q(20,177147))
        assert expand(G.subs(x,v))==g
        print("cross",i,j,v,g,"disc",simplify(discriminant(g,y)))
assert xs=={0,-2*r/3,2*r/3}
print("Three nodes per curve and nine distinct transverse intersections.")
