"""G1539-46. Exact first-face elimination, terminal certificates and jets."""
import sympy as sp

T, a, b, c, d, e, f, g = sp.symbols("T a b c d e f g")
G = 1 + a*T + b*T**2 + c*T**3 + d*T**4
L = 1 + e*T + f*T**2 + g*T**3
op = sp.Poly(3*T*G*L.diff(T) + T*G.diff(T)*L - 13*G*L + 13, T)
assert op.nth(0) == 0 and op.degree() == 6
coeffs = {}
for n, x in enumerate((e, f, g), start=1):
    eq = sp.Poly(op.nth(n).subs(coeffs), x)
    assert eq.degree() == 1 and eq.nth(1) == 3*n - 13
    coeffs[x] = sp.expand(-eq.nth(0) / eq.nth(1))
print("first face", coeffs)
tail = [sp.expand(op.nth(n).subs(coeffs)) for n in (4, 5, 6)]
assert [sp.expand(s*z.subs(a, 0)) for s, z in zip([7, 7, 14], tail)] == [
    55*b**2-63*d, 79*b*c, 66*b*d+35*c**2]
p4, p5, p6 = [sp.expand(s*z.subs(a, 1)) for s, z in zip([70, 35, 70], tail)]
assert p4 == 486-1539*b+1113*c+550*b**2-630*d
p5, p6 = [sp.expand(z.subs(d, p4.subs(d, 0)/630)) for z in (p5, p6)]
assert sp.degree(p5, c) == 1 and sp.degree(p6, c) == 2
J = sp.Poly(sp.resultant(p5, p6, c)*sp.Rational(105, 2), b, domain=sp.ZZ)
assert J.all_coeffs() == [2359878125, -5478536250, 1682729640, 2318045040,
                          -2281653360, 617888736]
low = sp.Poly(J, b, modulus=11)
assert low.degree() == 3 and low.is_irreducible
print("Rejected reduction at 11, degree", low.degree())
K43 = sp.Poly(J, b, modulus=43)
r43 = sp.Poly(b**1849-b, b, modulus=43) % K43
assert K43.degree() == 5 and K43.gcd(r43).is_one
print("J", J.as_expr(), "mod 43 remainder", r43.as_expr(), "gcd 1")

# Quadratic extension. Reconstruct h from the reciprocal square root
# via its first-order differential equation and directly check all identities.
w, z = sp.symbols("w theta")
minpoly = 6385729*z**2-4055474*z+684061
assert sp.Poly(minpoly, z, domain=sp.QQ).discriminant() < 0
assert minpoly.subs(z, 24) % 61 == 0


def red(x):
    return sp.rem(x, minpoly, z, domain=sp.QQ)


def at61(x):
    y = red(x).subs(z, 24)
    return int(sp.numer(y)) * pow(int(sp.denom(y)), -1, 61) % 61


k = [sp.Integer(1), sp.Integer(1), z, (555579*z-142317)/960260]
U, h = [1], [1]
for n in range(1, 6):
    U.append(red(-sum((13+6*n-5*j)*k[j]*U[n-j]
                      for j in range(1, min(n, 3)+1))*sp.Rational(1, 13+6*n)))
    h.append(red(-sum((n+j)*U[j]*h[n-j] for j in range(1, n+1))*sp.Rational(1, n)))
D = sum(red(sum(k[j]*h[i-j]*(13-3*i+4*j)
                for j in range(max(0, i-5), min(3, i)+1))/13)*w**(9-i)
        for i in range(9))
H = sum(h[i]*w**(6-i) for i in range(6))
wr = sp.Poly(3*D*H.diff(w)-2*D.diff(w)*H, w)
assert all(red(wr.nth(i)) == 0 for i in range(15) if i != 1)
assert red(wr.nth(1)) != 0 and red(D.coeff(w, 1)*H.coeff(w, 1)) != 0
err = sp.Poly(D**2-H**3, w)
assert all(red(err.nth(i)) == 0 for i in range(6, 19))
assert red(err.nth(5)) != 0
assert all(red(err.nth(5-i)-err.nth(5)*k[i]) == 0 for i in range(4))
print("terminal Wronskian and two inequivalent embeddings checked")
root = [sp.Integer(1)]
for n in range(1, 6):
    root.append(red((h[n]-sum(root[i]*root[n-i] for i in range(1, n)))/2))
assert list(map(at61, root)) == [1, 20, 8, 29, 22, 29]
M0, M1, M2 = root[3:]
num = red(30*M0*M2-63*M1**2)
den = red(8*M0*M2-20*M1**2)
assert all(at61(x) != 0 for x in [M0, M1, M2, den])
ratio = red(num * sp.invert(den, minpoly, z))
beta = red((15+7*ratio/3)/25)
value = red(J.eval(beta))
assert (at61(den), at61(num), at61(ratio), at61(beta), at61(value)) == (37, 45, 21, 5, 38)
assert value != 0
print("sqrt H at 61", list(map(at61, root)))
print("denominator, numerator, ratio, beta, J(beta) at 61",
      list(map(at61, (den, num, ratio, beta, value))))
print("J(beta) nonzero in the quadratic field")

# Independently check the coefficient comparisons in the deformations.
s, r, m, n, sigma = sp.symbols("s r m n sigma")
u = sp.Function("u")(w)
v = sp.Function("v")(w)
h0 = sp.Function("H")(w)
d0 = sp.Function("D")(w)
V = 3*d0*u+d0.diff(w)*v
A = 2*h0*u+h0.diff(w)*v
det = 3*d0*h0.diff(w)-2*d0.diff(w)*h0
lin = ((3-r)*V*h0.diff(w)-2*V.diff(w)*h0
       + 3*d0*A.diff(w)-(2-r)*d0.diff(w)*A)
assert sp.expand(lin - ((5-r)*u+v.diff(w))*det - v*det.diff(w)) == 0
ss, ww = s+sigma, w*(1+sigma/s)**(-2)
assert sp.cancel(ww*ss**4*ss.diff(s)*ww.diff(w)-w*s**4) == 0
for j, vv in ((1, -2*sigma*w), (2, m*w+n)):
    uu = -(vv.diff(w)+vv/w)/(5-j)
    assert sp.cancel(uu-(sigma if j == 1 else -(2*m+n/w)/3)) == 0
    assert sp.cancel(6-sp.Rational(2*(3*(5-j)-2+2),5-j)) == 0
Y0, Y1, Y2 = sp.symbols("M0 M1 M2")
left = (10*sigma**2-8*m/3)*Y2-4*n*Y1/3
q = (9*sigma**2-5*m)*Y1-n*Y0
assert sp.expand(3*(Y0*left-9*sigma**2*Y1**2)-4*q*Y1
                 - (30*Y0*Y2-63*Y1**2)*sigma**2+(8*Y0*Y2-20*Y1**2)*m) == 0
print("Two deformation identities and elimination verified.")
