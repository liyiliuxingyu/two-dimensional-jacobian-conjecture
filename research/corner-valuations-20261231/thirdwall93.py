"""Real incidence signs for the threefold model and the two nodal levels."""
from sympy import Poly, Rational as Q, symbols

r=symbols("r")
x=64*r**3/39**4-8*r/39
p=512*r**4-5694624*r**2+10556231283
f=x**3-39*x+r
assert Poly(f,r).monic()==Poly(r*p**2,r).monic()
assert x.subs(r,-r).expand()==-x
assert Poly(p,r).count_roots()==4
for a,b,j in [(48,49,1),(Q(93658,1000),Q(93659,1000),2)]:
    assert 0<a<b and b*b<8788
    assert p.subs(r,a)*p.subs(r,b)<0
    g=Poly(3*x**2-39,r)
    assert g.count_roots(a,b)==0
    if j==1:
        assert Poly(x,r).count_roots(a,b)==0 and x.subs(r,a)<0 and g.eval(a)>0
    else:
        assert g.eval(a)<0
    print("tangency",j,(str(a),str(b)),"reflected",4-j)
assert f.diff(r).subs(r,0)==9
print("simple contact at zero with the middle root")
# Cardinality check for the pure permutation equations.
for m in range(2,41):
    for s in range(m+1):
        vals=[t for t in range(m//2+1) if 2*m-4*t==2*s]
        for p0 in vals:
            for p1 in vals:
                assert p0+p1+s==m
print("integer arithmetic checked through 40 original sheets")
