"""Check the second and third rows and the exact higher multiplicity examples."""
from math import gcd
from fractions import Fraction
from sympy import symbols, Function, diff, expand, Rational, binomial

X, s, t = symbols("X s t")
a, b, c, d, p, q, U, V, f, g, u, v = (
    Function(k)(s) for k in "abcdpqUVfguv")


def jacobian(F, G):
    return expand(diff(F, X)*diff(G, s)-diff(G, X)*diff(F, s))


F = f+X*a+X**2*U+X**3*u
G = g+X*b+X**2*V+X**3*v
jac = jacobian(F, G)
one = a*diff(b,s)-b*diff(a,s)+2*U*diff(g,s)-2*V*diff(f,s)
two = (a*diff(V,s)-b*diff(U,s)+2*U*diff(b,s)-2*V*diff(a,s)
       +3*u*diff(g,s)-3*v*diff(f,s))
assert expand(jac.coeff(X,0) - a*diff(g,s)+b*diff(f,s)) == 0
assert expand(jac.coeff(X,1) - one) == 0
assert expand(jac.coeff(X,2) - two) == 0
T = p*V-q*U
subs = {a:c*p,b:c*q,diff(f,s):d*p,diff(g,s):d*q}
first = one.subs(subs).doit()
second = two.subs(subs).doit()
assert expand(first-c**2*(p*diff(q,s)-q*diff(p,s))+2*d*T) == 0
err = expand(second - (c*diff(T,s)-2*diff(c,s)*T))
assert expand(err-3*c*(U*diff(q,s)-V*diff(p,s))-3*d*(u*q-v*p)) == 0
print("three rows and two tangent decompositions verified")

# An unreduced fraction with a pole must be handled before specializing.
theta = s**2
p0, q0, c0 = 1, 3*theta/2, s
H = 3/(8*t)
T0 = p0*Rational(3,8)-q0*0
assert (c0**2*H.subs(t,theta)).cancel() == T0
assert expand(c0*diff(T0,s)-2*diff(c0,s)*T0) == -Rational(3,4)
assert jacobian(s**4+X*s, s**6+3*X*s**3/2+3*X**2/8) == -3*X**2/4
print("pole at theta=0 and order-two example verified")

pairs = rows = direct = 0
for ell in range(2,49):
    for h in range(2,ell+1):
        if ell % h:
            continue
        for p0 in range(2,13):
            if gcd(p0,ell//h) != 1:
                continue
            q0 = ell*p0-ell//h
            M, L = h*p0, h*q0
            nu = Fraction(q0,p0)
            assert nu > 1 and nu.denominator > 1
            assert gcd(M,L) == h and L == ell*(M-1)
            z = Fraction(1)
            for j in range(ell):
                zz = z*(nu-j)/(j+1)
                assert z*(L-M*j) == M*(j+1)*zz
                rows += 1
                z = zz
            assert z != 0 and (L-M*ell)*z == -ell*z
            pairs += 1
            if ell <= 10 and p0 <= 4:
                P = s**M+X*s
                Q = sum(binomial(Rational(q0,p0),j)*X**j*s**(L-j*(M-1))
                        for j in range(ell+1))
                assert jacobian(P,Q) == -ell*Rational(z.numerator,z.denominator)*X**ell
                direct += 1
                if ell == h and p0 == 2:
                    print("order, repetition, M, L, jacobian coefficient",ell,h,M,L,-ell*z)
print("models",pairs,"rows",rows,"separate expanded Jacobians",direct)
print("PASS - exact algebraic checks only, not polynomial Keller examples")
