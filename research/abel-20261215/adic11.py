"""G155--156. Exact polynomial substitutions. Valuation arguments are in the text."""
from sympy import symbols, expand, diff, cancel, Poly

w, r, D, D1, X, X1, S, S1, U, U1 = symbols("w r D D1 X X1 S S1 U U1")


def verify(z):
    assert cancel(z) == 0, cancel(z)


def mod_check(z, prime):
    num, den = cancel(z).as_numer_denom()
    assert not Poly(den, *variables, modulus=prime).is_zero
    assert Poly(num, *variables, modulus=prime).is_zero


def equation(d, t, E2):  # t = theta(d), E2 = E^2
    return 2*d*t - 3*d**2 + (w+3*E2/2)*d - 3*E2**2/16 - 3*w*E2/4 - r*w**3


def G(u, u1, x, x1):
    return (-3*u**2 + 2*u*u1 + 2*u*x*x1 - 3*w*u +
            x**3*x1 + x**2*u1 + 2*w*x*x1 + 2*w*u1 - r*w**3)


verify(equation(S-X**2/2, S1-X*X1, 2*X**2)
       - (-3*S**2+S*(2*S1-2*X*X1+w+6*X**2)
          - X**2*S1 + X**3*X1 - 2*w*X**2 - r*w**3 - 3*X**4))
verify(equation(U+w+X**2/2, U1+w+X*X1, 2*X**2)-G(U, U1, X, X1))
verify(G(U+r*w**2, U1+2*r*w**2, X, X1)
       - G(U, U1, X, X1).subs(r, 0)
       - 2*r*w**2*(-U+U1+X*X1+X**2) - r**2*w**4)
print("G155: both normal forms and the shift by r*w^2 checked")

z, T, L, K, L1, K1 = symbols("z T L K L1 K1")
variables = (z, w, T, L, K, L1, K1, r)
theta = lambda f: w*diff(f, w) + (T-z)*diff(f, z) + L1*diff(f, L) + K1*diff(f, K)
x, u = z-z**3/w, -3*z**4/w+2*z**2
g = G(u+z*L, theta(u+z*L), x+L+K, theta(x+L+K)).subs(r, 0)
g = expand(g.subs({L1:0, K1:K}))
constant = {T:0, L:0, K:0}
verify(g.subs(constant) - (-4*z**12/w**4+52*z**10/w**3-212*z**8/w**2
                           +168*z**6/w+12*z**4-16*w*z**2))
for p, rhs in ((T, x**4/z), (L, w*z), (K, x**2*z**3/w)):
    mod_check(diff(g, p).subs(constant) - rhs, 2)
mod_check((-u+theta(u)+x*theta(x)+x**2).subs(T, 0) - x*z**3/w, 2)
mod_check(z**10/w**2 - x**2*z**4 - z**6, 2)
print("G155d: cusp residual and all first variations checked")

A, B, C, a, b, c, Z, p = symbols("A B C a b c Z p")
D = A+w+B+C
# theta(A)=3a, theta(B)=b, theta(C)=c.
core = equation(D, 3*a+w+b+c, 4*p**2*Z**2)
H = 3*p**2*(2*D-w)*Z**2-3*p**4*Z**4
part0 = (6*a*A+2*(w+b)*C+2*(w+B)*c-3*(A**2+2*(w+B)*C)
         + w*C-r*w**3)
part1 = 6*a*B+2*A*b+2*c*C-3*(2*A*B+C**2)+3*w*(2*a-A)
part2 = 6*a*C+2*A*c+2*B*b-3*(2*A*C+B**2)+w*(2*b-3*B)
verify(core-H-part0-part1-part2)
print("G156a: all three components sum to the original polynomial")

V, V1, V2, P = symbols("V V1 V2 P")
variables = (V, V1, V2, P)
theta3 = lambda z: diff(z, V)*V1 + diff(z, V1)*V2 + diff(z, P)*(V-P-P**2)
quad = V*P**2+(V-V1)*P-(V2-V1+V**2)
mod_check(theta3(theta3(theta3(P)))-theta3(P)+quad, 3)
mod_check((V-V1-V*P)**2-(V**3+V**2-theta3(theta3(V**2)))-V*quad, 3)
print("G156c: Riccati equation implies quadratic and square test in characteristic 3")

# General delta and the shift from G158b.
delta = symbols("delta")
d, t = U+delta*w+X**2/2, U1+delta*w+X*X1
general = (2*d*t - 3*d**2 + (delta*w+3*X**2)*d
           - 3*X**4/4 - 3*delta*w*X**2/2 - r*delta*w**3)
verify(general-G(U, U1, X, X1).subs({w:delta*w, r:r/delta**2}))
print("G158b: general scaling for U checked")


def shifted(s, s1, delta=1):
    return (-3*s**2 + s*(2*s1-2*X*X1+delta*w+6*X**2-3*X)
            - X**2*s1 + X**3*X1 - 2*delta*w*X**2 - r*delta*w**3
            - 3*X**4 + 3*X**3 - r*w**2*X)


D, D1 = S-X**2/2, S1-X*X1
verify(shifted(S, S1, delta) -
       (2*D*D1-3*D**2+(delta*w-3*X+3*X**2)*D
        -3*X**4/4+3*X**3/2-3*delta*w*X**2/2-r*w**2*X-delta*r*w**3))

Y, J = symbols("Y J")
variables = (A, B, Y, J, w, delta, r)
s = (A+B)*A+Y+A+r*w**2+J+B
s1 = B*A+J+B
parts = ((delta*w+B)*Y+(A**2+B**2+A)*J+delta*w*A*(A+1)
         +Y**2+A*Y+r**2*w**4+J**2+(delta*w+B)*J+delta*w*B*(A+1))
mod_check(shifted(s, s1, delta).subs({X:A+B, X1:B})-parts, 2)
print("G160a--b: eta nonzero and parity formulas checked")

theta = lambda f: w*diff(f, w)+X1*diff(f, X)
s0 = X**2-X+w+r*w**2
res = shifted(s0, theta(s0))
verify(res-(X1*(X-1)*(2*w+X**2-2*X)+2*r*w**2*(X-1)*(X+X1)+r**2*w**4))
s1 = s0+r**2*w**2*(X**2-X+w)
co = Poly(shifted(s1, theta(s1)), r)
assert co.degree() == 4
variables = (X, X1, w)
for i in [0, 1]:
    verify(co.nth(i)-Poly(res, r).nth(i))
verify(co.nth(2)-w**2*(4*w**2+4*w*X**2+6*w*X*X1-4*w*X-4*w*X1
                         +2*X**4+4*X**3*X1-3*X**3-9*X**2*X1+X**2+4*X*X1))
mod_check(co.nth(2).subs(X1, 0)-w**2*X**2*(X-1), 2)
mod_check(co.nth(3), 2)
print("G160d--e: both residuals and divisibility by 2 checked")

# In G160f use x = g + y in place of X.
g, y, y1, v, v1 = symbols("g y y1 v v1")
x = g+y
s = x**2-g*x+w+r*w**2+v
s1 = 2*x*y1-g*y1+w+2*r*w**2+v1
check = (shifted(s, s1).subs({X:x, X1:y1}) +
         (g-1)*(-3*x*s+3*x**3-r*w**2*x))
verify(check - G(v+r*w**2, v1+2*r*w**2, y, y1)
       - g*(2*y*r*w**2+3*y*v)-g**2*(-y*y1+3*v-v1))
variables = (w, y)
a, x = y**3/w, y+y**3/w
mod_check(w*a**2*y+x**2*a*y**2-(x**2*(w*y+a*y**2)+w*y**3), 2)
print("G160f: nonzero constant and the adjusted cusp remainder checked")

h0, h1 = symbols("h0 h1")
H = h0+h1
variables = (h0, h1, A, B, delta, w, r)
x = A+B
s = H+x*(A-1)+delta*w+r*w**2
s1 = h1+B*(A-1)+delta*w
g = H**2+(x+delta*w)*H+x**2*h1+delta*w*x*B+r**2*w**4
mod_check(shifted(s, s1, delta).subs({X:x, X1:B})-g, 2)
mod_check(g.subs({h0:delta*w*B, h1:0})-delta**2*w**2*(B**2+B)-r**2*w**4, 2)
odd = B*H + delta*w*h0 + x*(1+x)*h1 + delta*w*B**2
odd_g = cancel((g-g.subs({w:-w, B:-B, h1:-h1}))/2)
mod_check(odd_g-odd, 2)
print("G160g: congruences at full precision modulo 2 checked")
