"""G147--152. Symbolic identities only. The formal example is not polynomial."""
import sympy as s

w, V, al, be, de, et, r = s.symbols("w V alpha beta delta eta r")
P, B, C, Q, E, D, U = [s.Function(k)(w) for k in "PBCQEDU"]
X = P+B*V+C*V**2+w*V**3
Y = Q+E*V+w*V**2
J = s.expand(X.diff(V)*Y.diff(w)-X.diff(w)*Y.diff(V))
expected = [
    B*Q.diff(w)-E*P.diff(w),
    B*E.diff(w)+2*C*Q.diff(w)-2*w*P.diff(w)-E*B.diff(w),
    B+2*C*E.diff(w)+3*w*Q.diff(w)-2*w*B.diff(w)-E*C.diff(w),
    2*C+3*w*E.diff(w)-2*w*C.diff(w)-E,
    w,
]
assert s.expand(J-sum(v*V**i for i, v in enumerate(expected))) == 0
F = (2*w*D*D.diff(w)-3*D**2+(de*w-3*et*E/2+3*E**2/2)*D
     -3*E**4/16+3*et*E**3/8-3*de*w*E**2/4+3*be*w**2*E/2-3*al*w**3)
h, d = E/(2*w), D/w
rhs = al-be*h+de*h**2-et*h**3+w*h**4
residual = d*(de-3*et*h+6*w*h**2-d+2*w*d.diff(w))/(3*w)-rhs
assert s.expand(F-3*w**3*residual) == 0
# Valqui, Guccione & Guccione arXiv:1310.8249v3, Eq. (3).
a = et*E/4-de*w/6
vgg = (4*w*D*D.diff(w)+6*a**2-de*w*E**2+3*be*w**2*E
       -6*al*w**3-6*(D-E**2/4+a)**2)
assert s.expand(vgg-2*F) == 0
normal = F.subs({be:-et*r/3, al:de*r/3})
two = (w*(E**2+2*U)*(E*E.diff(w)+U.diff(w))-3*U**2
       +(2*de*w-3*et*E)*U-2*de*w*E**2-2*r*et*w**2*E-4*r*de*w**3)
assert s.expand(4*normal.subs(D,(E**2+2*U)/4).doit()-two) == 0
print("Jacobian coefficients, elimination, published equation, 2-adic substitution: OK")
x, y, z = s.symbols("x y z")
low = F.subs({E:et+x*w**2+y*w**3,D:-et**2/4+de*w+r*w**2+z*w**3})
low = s.expand(low.doit())
assert [low.coeff(w,i) for i in range(4)] == [
    0, 0, s.expand(et*(et*r+3*be)/2), de*r-3*al]
series = -s.Rational(1,4)+w+w**2
example = normal.subs({et:1,de:1,r:1,E:1+w**2})
for j in range(4, 13):
    pol = s.expand(example.subs(D,series+z*w**j).doit()).coeff(w,j)
    assert pol.coeff(z) == -s.Rational(j-3,2)
    series -= w**j*pol.subs(z,0)/pol.coeff(z)
test = s.expand(example.subs(D,series).doit())
assert all(test.coeff(w,i) == 0 for i in range(13))
print("Formal solution through order 12:",series)
print("Initial-value comparison:",series.diff(w,2).subs(w,0),2-2*(1+w**2).diff(w,2))
