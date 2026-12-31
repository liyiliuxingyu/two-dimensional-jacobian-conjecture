"""Rational certificates for the double cover and the real quadratic."""
from sympy import Poly, Rational as Q, resultant, symbols

x,r=symbols("x r")
f=x**3-39*x+r
m=13*r**2/1728-8671*r/10368+Q(328783,20736)
w=4*r**2-598*r+20917
h=32*(x-m)**2+(8*r-169)*w**2/(128*104976)
assert Poly(h,x).discriminant().expand()==(-(8*r-169)*w**2/104976).expand()
g=resultant(f,h,x)
p=(r**7-186*r**6-15*r**5+1778266*r**4-93956913*r**3-
   1063155942*r**2+151345414791*r-2052874854810)
assert Poly(g,r).monic()==Poly((r-18)*p**2,r).monic()
assert Poly(p,r).is_sqf

def cover(poly,ranges):
    eq=Poly(poly,r)
    assert eq.count_roots()==len(ranges)
    for a,b in ranges:
        assert a<b and eq.eval(a)*eq.eval(b)<0
    print(eq.degree(),"degree; real roots",[(str(a),str(b)) for a,b in ranges])

cover(p,[(-Q(93621,1000),-Q(93620,1000)),(-41,-40),(18,19)])
cover(w,[(55,56),(93,Q(1874,20))])
assert 93**2<8788 and Q(93621,1000)**2<8788
assert Poly(8788-r**2,r).eval(-94)<0
assert g.subs(r,18)==0 and p.subs(r,18)!=0
assert h.subs({x:6,r:18})==0 and f.subs({x:6,r:18})==0

def order(a,pattern):
    # Each entry witnesses a real root by a sign change.
    by={"H":Poly(h.subs(r,a),x),"T":Poly(f.subs(r,a),x)}
    assert all(p[2]<=q[1] for p,q in zip(pattern,pattern[1:]))
    for key,lo,hi in pattern:
        t=by[key]
        assert t.eval(lo)*t.eval(hi)<0
    assert len(pattern)==5
    print("r",a,"order","".join(s[0] for s in pattern))
order(0,[("T",-7,-6),("T",-1,1),("H",2,3),("T",6,7),("H",28,30)])
order(20,[("T",-7,-6),("T",0,Q(3,5)),("H",Q(3,5),1),("H",3,4),("T",5,6)])
# A tangency in each interval. Distinguish D1,D2,D3 and inner or outer.
# Solve for the common X by reducing f modulo h.
rem=Poly(f,x).rem(Poly(h,x,domain="QQ[r]"))
num=-rem.nth(0); den=rem.nth(1)
print("common root from the linear remainder")
def sign(expr,I):
    P=Poly(expr,r)
    assert P.count_roots(*I)==0
    v=P.eval(I[0])
    return 1 if v>0 else -1
def tangent(I,j):
    assert sign(den,I)!=0
    # The sign of 3X^2-39 distinguishes the middle root.
    q=sign(3*num**2-39*den**2,I)
    if j==2: assert q<0
    if j==3: assert q>0 and sign(num*den,I)>0
    assert sign(den*(num-m*den),I)<0
    print("inner with",j,"in",I)
for I,j in [((-Q(93621,1000),-Q(93620,1000)),2),((-41,-40),3),((18,19),2)]:
    pi=Poly(p,r)
    for _ in range(18):
        a,b=I
        c=(Q(a)+Q(b))/2
        I=(a,c) if pi.eval(a)*pi.eval(c)<0 else (c,b)
    tangent(I,j)

a=Q(169,8)
assert 0<m.subs(r,a)<3 and f.subs({r:a,x:m.subs(r,a)})<0
assert 3*3**2<39
assert sign(f.subs(x,m),(55,56))<0 and sign(m+7,(55,56))<0
assert sign(f.subs(x,-7),(55,56))<0
print("the first nonreal collision lies strictly left of T1")

I=(Q(93679,1000),Q(93680,1000))
assert w.subs(r,I[0])*w.subs(r,I[1])<0 and I[1]**2<8788
assert sign(m,I)>0 and sign(m*m-13,I)<0 and sign(f.subs(x,m),I)<0
print("the second node lies strictly between T2 and T3 in",I)
assert Poly(w,r).gcd(Poly(p,r)).degree()==0
