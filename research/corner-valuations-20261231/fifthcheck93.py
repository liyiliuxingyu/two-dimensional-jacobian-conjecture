"""Exact calculations for a family with the same positive part of XY."""
from itertools import combinations
from sympy import Poly, QQ, diff, expand, gcd, resultant, symbols

x,y,u,v,r=symbols("x y u v r")
A=-39
R=y**2-x**3-A*x
def vals(z):
    p=-z*(z**4+8*z**2+27)/18
    s=2*(z**4+5*z**2+9)/3
    b=-3*z*(z**2+2)
    return expand(p**2+s),expand(p**3+3*p*s/2+b)
X,Y=vals(v)
J=expand(Y**2-X**3-A*X)
assert J.expand()==expand(-(v**2-2)*(2*v**2+9))
x5=X.subs(v**2,u)
r5=J.subs(v**2,u)
g5=resultant(x-x5,r-r5,u)
g3=x-8*r/A-(8*r/A)**3/(8*A)
g0=r**2-8788
def orig(g):
    return expand(g.subs(r,R))
graphs={"3":g3,"5+":g5,"5-":g5.subs({x:-x,r:-r}),"nodal":g0}
def evaluate(g):
    return Poly(g.subs({x:X,r:J}),v,domain=QQ).monic()
def resid(f,g):
    return Poly(resultant(f,g,u),v,domain=QQ).monic()
def pair(a,b):
    return Poly(resultant(a,b,x),r,domain=QQ).monic()


assert gcd(diff(X,v),diff(Y,v))==1
print("X:",X)
print("Y:",Y)
print("R:",J)
print("immersion gcd:",gcd(diff(X,v),diff(Y,v)))
print("graph:",104976*g5)
assert expand(Poly(g5,x).discriminant()+
              (8*r-169)*(4*r**2-598*r+20917)**2/104976)==0
assert evaluate(g5).is_zero
f=resid(((X-X.subs(v,u))/(v-u)).cancel(), ((Y-Y.subs(v,u))/(v-u)).cancel())
assert f.degree()==22 and f.is_sqf
print("self resultant:",f.as_expr().factor())
allpull=[f]
for key,d in [("3",12),("5-",20),("nodal",8)]:
    h=evaluate(graphs[key])
    assert h.degree()==d and h.is_sqf
    assert gcd(h,Poly(Y,v)).degree()==0
    allpull.append(h)
    print("pullback on 5+ of",key,h.degree(),"squarefree and coprime to Y")
for p,q in combinations(allpull,2):
    assert gcd(p,q).degree()==0
print("the four parameter sets on 5+ are pairwise disjoint")
g=pair(g3,g0)
assert g.degree()==2 and g.is_sqf
D0=x**3-39*x+r
assert gcd(g,pair(g3,D0)).degree()==0
print("both nodal levels meet 3 away from Y=0")
# Either choice of the third model can be scaled to this graph.
# Test the nodal levels on 5+ separately over the quadratic field.
from sympy import sqrt
for s in [-1,1]:
    level=26*s*sqrt(13)
    f=Poly(J-level,v,extension=True)
    assert f.degree()==4 and f.is_sqf
    print("level",s,"has four simple preimages")
for g in [orig(g3),orig(g5),orig(graphs["5-"])]:
    print("degrees in X,Y",Poly(g,x,y).degree(x),Poly(g,x,y).degree(y))
