"""G221. Taylor jets from the original identity, over the rational field."""
from sympy import Symbol, symbols, expand, cancel, Poly

if not __debug__:
    raise RuntimeError("Enable assertions")

x = Symbol("x")
s,u,v,h,i = symbols("s u v h i")
z,j,k,l = symbols("z j k l")
D,R = symbols("D R")
t = z-3
S = s+u*x+v*x**2+h*x**3+i*x**4
Z = z+j*x+k*x**2+l*x**3
T = 3*x-3+Z
# w/w0 satisfies T(x)*phi'(x)=phi(x), phi(0)=1.
phi = x**0
for n in range(1,4):
    a = expand(phi-T*phi.diff(x)).coeff(x,n-1)
    phi += cancel(a/(n*t))*x**n
assert all(cancel(expand(T*phi.diff(x)-phi).coeff(x,r))==0 for r in range(3))
d = D*phi
r = R*phi**2
F = ((2*S-x*x)*(T*S.diff(x)-x*T) - 3*S**2
     + S*(d+6*x**2-3*x) - 2*d*x**2-r*d - 3*x**4+3*x**3-r*x)
A = 3-2*z+D/t+2*j*u+4*t*v
N = R*(1+3*D/t)-D*u-2*t*u**2
L = (6-3*z+D/t)*u-2*D-2*R/t+(3+2*j)*u**2+6*t*u*v+D*v
L += ((6+4*j)*v+6*t*h+2*k*u+D*(1-3-j)/(2*t**2)-2*j)*s+3*j*R*D/(2*t**2)
F0 = s*(D+2*t*u-3*s)-R*D
E = expand(F)
for n, expect in enumerate((F0,A*s-N,L)):
    assert not cancel(E.coeff(x,n)-expect)
    print("Taylor",n,"OK")
F3 = cancel(E.coeff(x,3))
assert not cancel(F3.subs({s:0,u:0,D:0,R:0})-((9-4*z)*v+4*t*v**2+z))
# Check F3=9v-3u+R/9+z modulo valuation >2 in the zero branch.
def order(c):
    p,q = int(c.p),int(c.q)
    return (p & -p).bit_length()-(q & -q).bit_length()


def beyond(expr, vars_, weights, bound):
    num, den = cancel(expr).as_numer_denom()
    shift = order(den.subs({y:0 for y in vars_}))
    assert all(order(c)>=shift for c in Poly(den,*vars_).coeffs())
    terms = Poly(num,*vars_).terms()
    for e,c in terms:
        if not c:
            continue
        nominal = order(c)-shift+sum(a*b for a,b in zip(e,weights))
        # All variables in this call have strict lower bounds.
        assert nominal>bound or nominal==bound and any(e), (e,c,nominal)
    return len(terms)

vs = (D,R,s,u,v,h,i,z,j,k,l)
count = beyond(F3-9*v+3*u-R/9-z,vs,[1]*11,2)
print("Taylor 3 zero branch: terms beyond 2",count)

# Exact substitutions in the constant equation. The error estimates and
# incompatible support conditions are separate hand arguments.
s0 = (R-u*D+6*u**2)/3
g = expand(F0.subs({s:s0,z:0}))
principal = -u*(D**2+6*R)/3-12*u**3-R**2/3
assert not expand(g-principal-4*u**2*D+2*D*R/3+3*(s0**2-R**2/9))
print("nonzero principal terms",principal)
g = expand(F0.subs({s:R/3+D**2/9,u:D/3-R/9,z:0}))
assert not expand(27*g+3*(D**3+12*D*R+R**2)+4*D**2*R+D**4)
print("zero approximation",g)
# Coefficients at all residue roots are evaluated using Hensel's lemma.
# These identities over Q make no assumption on the degree of X.
print("Exact jet checks passed.")
