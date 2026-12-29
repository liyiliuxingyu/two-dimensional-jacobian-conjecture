"""Q201d. Contradiction for b_R=4, first row (1,5), bridge length two."""
from sympy import Poly, cancel, diff, expand, fraction, groebner, symbols

q,a,c,S,P,j,l,r,t,y,h,X = symbols("q a c S P j l r t y h X")
E = q**2-1
R = q*(c-a*q)
D = E**2*(q**2+(S**2-2*P)*q+P**2)-S*E*R*(q+P)+P*R**2
N = Poly((R**3-2*R*q*E**2+2*a*(R**2*E-q*E**3)+j*R*E**2+l*E**3)*D
         -E**4*((r*q+S*t-P*r)*E-t*R),q)
assert N.degree() == 12
for k in (1,-1):
    v = R.subs(q,k)
    assert expand(N.eval(k)-P*v**5) == 0
    identity = P*v**4*(4*c*k-5*a-2*S-2*k*S/P)
    assert expand(k*N.diff().eval(k)-N.eval(k)-identity) == 0


def norm(f):
    value = cancel(f.subs({S:-5*a/2,P:-5/(4*h),c:a*h,r:r*a,l:l*a})/a)
    ans = cancel(value.subs(a**2,X))
    assert a not in ans.free_symbols and cancel(ans.subs(X,a**2)-value) == 0
    return ans


L = [norm(N.nth(i)) for i in range(13)]
for i,x in [(12,l),(11,r),(10,t)]:
    assert diff(L[i],x) in (1,-1) or 2*diff(L[i],x)==3
    val = cancel(-L[i].subs(x,0)/diff(L[i],x))
    L = [cancel(g.subs(x,val)) for g in L]
    assert L[i] == 0
equations = []
for f in L[3:10]+[L[0]-L[2]]:
    num,den = fraction(cancel(f))
    assert Poly(den,h).is_monomial and den.free_symbols <= {h}
    equations.append(num)
I = groebner(equations+[y*X*h*(h*h-1)-1],j,X,h,y,order="grevlex",domain="QQ")
assert [g.as_expr() for g in I.polys] == [1]
print("Q201d paired-root obstruction over QQ",I)
