"""Mixed-multiplicity certificate. The small-field reduction tests minors;
only nonzero minors transfer to characteristic zero.
"""
import sympy as s

x, b = s.symbols("x b")
g = 6385729*b**2-4055474*b+684061
assert s.Poly(g,b,domain=s.QQ).is_irreducible
p = 61
u0 = 24
assert g.subs(b,u0)%p == 0


def red(z):
    return s.rem(z, g, b, domain=s.QQ)


def md(z):
    v = s.sympify(z).subs(b,u0)
    return int(s.numer(v))*pow(int(s.denom(v)),-1,p)%p


def polynomial(a):
    return sum(z*x**(len(a)-1-i) for i,z in enumerate(a))


k = [1,1,b,(555579*b-142317)/960260]
u = [1]
h = [1]
for n in range(1,6):
    u.append(red(-s.Rational(1,13+6*n)*sum(
        k[j]*u[n-j]*(13+6*n-5*j) for j in range(1,min(n,3)+1))))
    h.append(red(-s.Rational(1,n)*sum(
        u[j]*h[n-j]*(n+j) for j in range(1,n+1))))
d = [red(sum((13-3*i+4*j)*k[j]*h[i-j]
             for j in range(max(0,i-5),min(i,3)+1))*s.Rational(1,13)) for i in range(9)]
H, D = x*polynomial(h), x*polynomial(d)
wr = s.Poly(2*D.diff(x)*H-3*D*H.diff(x),x)
c = red(wr.nth(1))
assert c != 0 and all(red(wr.nth(j)) == 0 for j in range(15) if j != 1)
assert red(h[-1]*d[-1]) != 0
err = s.Poly(D**2-H**3,x)
assert all(red(err.nth(j)) == 0 for j in range(6,19))
assert red(err.nth(5)) != 0
assert all(red(err.nth(5-j)-k[j]*err.nth(5)) == 0 for j in range(4))
print("Quadratic field. Exact Wronskian and remainder verified.")
h, d = [md(e) for e in h], [md(e) for e in d]
assert h == [1,40,50,12,48,60] and d == [1,60,4,19,40,59,57,48,15]
assert md(c) == 15 and md(k[-1]) == 49
print("mod",p,"b",u0,"h",h,"d",d,"constant",md(c))
H = x*polynomial(h)
A,B,C = s.symbols("A B C")
N = x*(A*x+B)
F = s.expand((N.diff(x)*H-2*N*H.diff(x)+C*H)/(2*x))
E = s.div(s.expand(F*F)/4,H,x)[0]
R = s.Poly(s.expand(x*F**3-2*x*F*E*H-C*F**2*H+C*E*H**2),A,B,C)


def monomials(n):
    return [(i,j,n-i-j) for i in range(n+1) for j in range(n+1-i)]


cols = [H*(x**j).diff(x)-3*x**j*H.diff(x) for j in range(1,15)]
cols += [H**3] + [R.coeff_monomial(v) for v in monomials(3)]
assert max(s.degree(v,x) for v in cols) == 19
assert all(v.subs(x,0)==0 for v in cols)
M = [[md(s.expand(z).coeff(x,j)) for z in cols] for j in range(1,20)]


def reduce_rows(matrix, limit):
    a = [row[:] for row in matrix]
    rows = list(range(len(a)))
    cols = []
    scale = 1
    for i in range(limit):
        t = len(cols)
        k = next((r for r in range(t,len(a)) if a[r][i]),None)
        if k is None:
            continue
        cols.append(i)
        a[k],a[t] = a[t],a[k]
        rows[k],rows[t] = rows[t],rows[k]
        scale = scale*a[t][i]%p
        a[t] = [v*pow(a[t][i],-1,p)%p for v in a[t]]
        for j in range(len(a)):
            if j != t:
                a[j] = [(v-a[j][i]*u)%p for v,u in zip(a[j],a[t])]
    sel = rows[:len(cols)]
    assert int(s.Matrix(matrix).extract(sel,cols).det(method="domain-ge"))%p == scale != 0
    print("rows",sel,"columns",cols,"minor",scale)
    return a,len(cols)


m,t = reduce_rows(M,15)
assert t==15
last = [r[15:] for r in m[15:]]
print("Four cubic rows",last)
# 24 products of four cubics by the six monomials of degree two.
def product(row,w):
    v = {tuple(i+j for i,j in zip(u,w)):c for u,c in zip(monomials(3),row)}
    return [v.get(z,0) for z in monomials(5)]


products = [product(row,w) for row in last for w in monomials(2)]
_,r = reduce_rows(products,21)
assert r == 21
print("All degree-five monomials are in the span. All exact checks passed.")
