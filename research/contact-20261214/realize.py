"""Polynomial identities for the first admissible h=5, d=2, j=5 model."""
from sympy import Matrix, Poly, Rational, symbols, expand, diff

if not __debug__:
    raise RuntimeError("Enable assertions")

x, y, u = symbols("x y u")
h, d, j = 5, 2, 5
q = (j + 1)//2
n = (h*q - 1)//d
assert (n, d*n, q) == (7, 14, 3)
f = x**2-y**h


def reduce_column(k):
    # Reduce powers of x via x^2 = u + y^h. The odd part integrates directly.
    even, primitive = 0, 0
    for (a,b), coeff in Poly(y**k*(x-y**d)**n, x,y).terms():
        term = coeff*y**b*(u+y**h)**(a//2)
        if a % 2:
            primitive += term.integrate(y)/2
        else:
            even += term
    rem = [0]*(h-1)
    for (a,b), coeff in Poly(even, u,y).terms():
        t = coeff*u**a
        while b >= h-1:
            s = b-h+1
            primitive += t*x*y**s/(2*s+h)
            t = -t*u*Rational(2*s, 2*s+h)
            b -= h
        if t:
            rem[b] += t
    return expand(primitive), Matrix(rem).applyfunc(expand)


data = [reduce_column(k) for k in range(h)]
mat = Matrix.hstack(*(v for _, v in data)).applyfunc(lambda a: expand(a/u**q))
assert all(Poly(z, u) is not None for z in mat)
B = mat[:,1:]
coeffs = Matrix([B.det()]).col_join(-B.adjugate()*mat[:,0])
assert (mat*coeffs).applyfunc(expand) == Matrix.zeros(h-1,1)
V = expand(sum(c*y**k for k,c in enumerate(coeffs)).subs(u,f))
g = expand(sum(c*row[0] for c,row in zip(coeffs,data)).subs(u,f))
v0 = V.subs({x:0,y:0})
assert v0 != 0
g, V = expand(g/v0), expand(V/v0)
assert expand(diff(f,x)*diff(g,y)-diff(f,y)*diff(g,x)-(x-y**d)**n*V) == 0
assert min(5*a+2*b for (a,b) in Poly(g,x,y).monoms()) == 25
assert min(a for (a,) in Poly(g.subs(x,y**2),y).monoms()) == 10
# y(t) = t*(1-y(t))^(-1/4), t^4 = f(y^2,y). Terms through t^4 suffice.
t = symbols("t")
yt = t + t**2/4 + 7*t**3/32 + t**4/4
assert all(Poly(yt**4-yt**5-t**4,t).nth(i)==0 for i in range(8))
jet = sum(c*yt**a for (a,),c in Poly(g.subs(x,y**2),y).terms() if a <= 13)
J = Poly(jet,t)
assert J.nth(10) != 0 and J.nth(11) == 0 and J.nth(13) != 0
assert J.nth(13) == ((1-y**2)**7).integrate((y,0,1))/2
print("C7 model: h=5 d=2 j=5 e=8, V(0)=1, Jacobian identity exact")
print("target coefficients at 10, 11, 12, 13:", [J.nth(i) for i in range(10,14)])
