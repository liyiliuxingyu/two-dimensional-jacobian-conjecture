"""Exact cross-checks for G3264--3271. These do not prove the geometry."""
import sympy as s

assert __debug__
T,t,X,Y,L=s.symbols("T t X Y L")
def cross(f):
    a,b=s.together(f).as_numer_denom()
    return a.subs(t,T)*b-a*b.subs(t,T)
for z,d in ((t**3,3), ((t**2+2)/(1-t),2), (t**3/(t**4+1),4)):
    # The two particular functions generate z, since g/f=z.
    f=z**2+3
    g=f*z
    h=s.Poly(s.gcd(cross(f),cross(g)),T,t)
    assert h.degree(T)==h.degree(t)==d
    assert h.monic()==s.Poly(cross(z),T,t).monic()
print("G3264: symmetric gcd and two equal degrees at 3 test maps")

a,b,c,H=[s.Function(k)(t) for k in ("a","b","c","H")]
A,B,C,D=[s.Function(k)(t) for k in ("A","B","C","D")]
F=A+X*B+Y*C+X*Y*D
diff=lambda r:s.diff(r,t)
assert s.expand((B+Y*D)*(C+X*D)-(B*C-A*D)-D*F)==0
rp=diff(A+X*B)*(C+X*D)-(A+X*B)*diff(C+X*D)
rq=diff(A+Y*C)*(B+Y*D)-(A+Y*C)*diff(B+Y*D)
assert s.expand(diff(F)*(C+X*D)-F*diff(C+X*D)-rp)==0
assert s.expand(diff(F)*(B+Y*D)-F*diff(B+Y*D)-rq)==0
forms={A:D*(b*c-H),B:b*D,C:c*D}
assert s.expand(F.subs(forms)-D*((X+c)*(Y+b)-H))==0
for r,x,p,q in ((rp,X,b,c),(rq,Y,c,b)):
    crit=diff(p)*L**2-diff(H)*L+diff(q)*H
    assert s.expand(r.subs(forms).doit().subs(x,L-q)-D**2*crit)==0
print("G3267--3269: product, two eliminants and two normalized quadratics")

data={A:a,B:b*D,C:s.Integer(1)}
xpoly=s.Poly(s.expand(rp.subs(data).doit()),X)
ypoly=s.Poly(s.expand(rq.subs(data).doit()),Y)
assert xpoly.LC()==D**2*diff(b)
assert ypoly.LC()==-diff(D)
assert s.expand(xpoly.as_expr().subs({diff(D):1,D:0})-
                diff(a)-X*(b-a))==0
for k in range(1,20):
    # Divide the complete Y-polynomial by t**(k-1).
    expected=diff(a)*t*(b+Y)-(a+Y)*(t*diff(b)+k*(b+Y))
    assert s.expand(ypoly.as_expr().subs(D,t**k).doit()-t**(k-1)*expected)==0
print("G3270: vanishing leading term and 19 exact denominator specializations")

U,V=s.symbols("U V")
red=(X*U+V)*(Y*U+V)
assert red.subs({U:-1,V:X})==0
assert red.subs({U:-1,V:Y})==0
AA,BB,CC,DD=[s.expand(red).coeff(X,i).coeff(Y,j)
             for i,j in ((0,0),(1,0),(0,1),(1,1))]
assert s.expand(BB*CC-AA*DD)==0
assert s.gcd_list([AA,BB,CC,DD])==1
print("G3271: reducible quadratic has two roots and no fixed parameter")
