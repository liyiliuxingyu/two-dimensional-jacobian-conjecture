"""A32--38: finite examples, exact identities and parameter arithmetic."""
from math import gcd
import sympy as s

if not __debug__:
    raise RuntimeError("Assertions are required")

X, W, t, Z, c1, c2, c3, theta = s.symbols("X W t Z c1 c2 c3 theta")
A = X**4*W-c1*X**3-c2*X**2-c3*X-theta
new_W = c1*t+c2*t**2+t**3*(Z+c3)+theta*t**4
assert s.cancel(A.subs({X: 1/t, W: new_W})-Z/t) == 0
assert s.Matrix([1/t,new_W]).jacobian([t,Z]).det() == -t
a, b0, b1 = s.symbols("a b0 b1")
P = t*Z+a*Z**2
Q = t+(b0+b1*t)*Z
J = s.Matrix([P,Q]).jacobian([t,Z]).det().expand()
assert J.coeff(Z,0) == -t and J.coeff(Z,1) == b0-2*a
assert s.cancel(X**2*P.subs({Z:A/X, t:1/X})-A-a*A**2) == 0

# Symbolic exponents only: m,n,j are not finite search variables here.
j = s.symbols("j")
m, n = 2*j+1, 3*j+1
delta = (m-m/(4*n))/(3*m)
assert s.cancel(4*delta-1-j/n) == 0
assert s.cancel(4*n*delta-(2*m-1)) == 0
assert s.cancel(3*(m+n)-1-5*n) == 0
assert s.expand(2*(2*m-1)+2-4*m) == 0
assert s.expand(3*(2*m-1)+1-4*n) == 0
assert s.expand(2*m-1-(n+1)-(j-1)) == 0
assert s.expand(4*m-2*(n+1)-2-(2*j-2)) == 0
assert s.expand(4*n-3*(m+1)-(6*j-2)) == 0
print("A35-38: chart inverse, first-order Jacobian, divisors and genera verified symbolically.")

for i in range(1, 1001):
    M, N = 2*i+1, 3*i+1
    assert gcd(M,N) == gcd(4*M,4*N,3-4*M) == 1
    assert divmod(3*M,N) == (2,1)
    assert gcd(N,i) == 1 and 1 < 4*s.Rational(2*M-1,4*N) < 2
    # Power cancellation in the two original leading faces of A32.
    k = i%8+2
    for u in (0,1,3):
        for d in (M,N):
            old, new = (u+k)*d, (u+1)*d
            assert new < old
for k in range(2, 8):
    for u in (0,1,3):
        top = W**u*(W**k-theta*X)**2
        assert s.cancel(top.subs(X,X+W**k/theta)-W**u*theta**2*X**2) == 0
print("A32-38: 18 polynomial shears, 1000 parameter and rotation checks (not a general proof).")
