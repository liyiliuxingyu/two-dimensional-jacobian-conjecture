"""A39--42. Symbolic checks and a finite independent dimension comparison."""
from sympy import Function, symbols, diff, expand, cancel, Matrix, Poly
if not __debug__:
    raise RuntimeError("Assertions are required")


def jac(a, b, x, y):
    return diff(a, x)*diff(b, y)-diff(a, y)*diff(b, x)


t, Z, X, W, c1, c2, c, T, w, r = symbols("t Z X W c1 c2 c theta w r")
A = X**4*W-c1*X**3-c2*X**2-c*X-T
e = -T*c2
h = T**2*c1+T*c2*c
L1 = Z+T*t
L2 = Z*(L1+c)
L3 = Z*(L2+e)
L4 = Z*(L3+h)
for L in (L1,L2,L3,L4):
    original = cancel(L.subs({t:1/X, Z:A/X}))
    Poly(original, X, W)
    assert cancel(original.subs({X:1/t, W:c1*t+c2*t**2+(Z+c)*t**3+T*t**4})-L) == 0
assert cancel(jac(L4,1/Z,t,Z)+T*Z) == 0
assert cancel((w*r**3-h*r**2-e*r-c-1/r).subs({w:L4,r:1/Z})-T*t) == 0
bad = (t*Z+Z**2/2, t+Z)
assert jac(*bad,t,Z) == -t
assert 2*bad[0].subs({t:1,Z:-1}) == -1
print("A39-41: polynomiality of four basis elements, inverse and nonpolynomial control.")

a,b,d,u,v = (Function(s)(w) for s in "abduv")
B,V,U = (b+h)/w, (v+h)/w, (u+e+h*(v+h)/w)/w
P,Q = a+b*r+w*r**2, d+u*r+v*r**2+w*r**3
assert cancel(P-(a+h*B+e+B*(w*r-h)+(w*r**2-h*r-e))) == 0
assert cancel(Q-(d+h*U+e*V+c+U*(w*r-h)+V*(w*r**2-h*r-e)+(w*r**3-h*r**2-e*r-c))) == 0
da,db,dd,du,dv = (diff(s,w) for s in (a,b,d,u,v))
coeffs = [da*u-b*dd,2*da*v+db*u-b*du-2*w*dd,
          3*w*da+2*db*v+u-b*dv-2*w*du,3*w*db-b+2*v-2*w*dv,w]
assert expand(jac(P,Q,w,r)-sum(val*r**i for i,val in enumerate(coeffs))) == 0
print("A42: two reconstructions and all five determinant coefficients verified symbolically.")

rows = 0
for j in range(1,301):
    m,n = 2*j+1,3*j+1
    for lim,dim in ((m,3*j+4),(n,6*j+5)):
        basis = {4*a for a in range(lim+1)}
        for i,cost in enumerate((n,m,j+1), start=1):
            basis.update(4*a+i for a in range(lim-cost+1))
        assert len(basis) == dim
        for i in range(4*lim+1):
            lo = max(0,(n*i-lim+n+j-1)//(n+j))
            freedom = max(0, i+1-lo-(i+3)//4)
            assert freedom == int(i in basis)
            rows += 1
print("A41: independent numerical dimensions through j=300, rows:", rows)
