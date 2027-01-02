"""G6001-G6006: identities over QQ and separate tests of Laurent precision."""
from sympy import symbols, expand, Poly, QQ

z, b, c, k = symbols("z b c k")
X = z**3+b*z**2+c*z+k
D = z**4
for j in range(3, -1, -1):
    D += expand(X**3-z*D**2).coeff(z,j+5)/2*z**j
A = -expand(X**3-z*D**2).coeff(z,3)
resid = expand(X**3+A*X-z*D**2)
N = b**2-4*c
f = -3*N*(b*N+16*k)/128
g = N*(25*b**5-128*b**3*c+408*b**2*k+112*b*c**2-480*c*k)/1024
h = -N*(9*b**6-460*b**4*c+576*b**3*k+1712*b**2*c**2
        -8448*b*c*k-64*c**3+9216*k**2)/16384
assert expand(resid-k**3-A*k-f*z**4-g*z**2-h*z) == 0
assert expand(g.subs(k,-b*N/16)+b*N**3/2048) == 0
assert expand(A.subs({b:0,k:0})-c**3/8) == 0
assert expand(resid.subs({b:0,k:0})+c**4*z/64) == 0
print("cubic exact identities OK: normalized b=k=0, A=c^3/8, slope=-c^4/64")

# Compute the defect degrees directly after common denominators are cleared.
t,s = symbols("t s")
def deg(p):
    return Poly(p,t,domain=QQ).degree()

def lam(P):
    L = Poly(P,s,domain=QQ)
    rem = Poly(s*P.diff(s)**2,s,domain=QQ).rem(L)
    return rem.nth(L.degree()-1)/L.LC()

count = 0
for e, r in ((3,3),(5,3),(7,5),(9,3)):
    P = 2*s**r+3*s**(r-2)-s+5
    L = Poly(P,s,domain=QQ)
    part = Poly(s*P.diff(s)**2,s,domain=QQ).quo(L).as_expr()
    for S in (t**e, t*(t-1)**(e-1), t**e+2*t+1):
        H, U = t, S.diff(t)
        # g may have poles here. Multiplication by S clears them.
        G = H*U**2
        M = P.subs(s,S)
        for v in (1,e-1):
            Z = 7*t**v+3*t+1
            R = expand(M+Z)
            V = R.diff(t)
            d = e*r
            # Test c + 2*r*g, b - r^2*g/S, and the claimed approximation to a.
            assert deg(-2*H*V*U*S+2*r*G*R)-(d+e) <= -e-1
            assert deg(H*V**2*S**2-r**2*G*R**2)-(2*d+2*e) <= -2*e-1
            rhs = S*G*part.subs(s,S)+(lam(P)-r**2*Z)*G+2*r*H*U*Z.diff(t)*S
            assert deg(H*V**2*S**2-R*rhs)-(d+2*e) <= -e-1
            count += 1
        if S == t**e:
            R = M+3*t
            delta = -2*H*U*(R.diff(t)*M-M.diff(t)*R)
            assert deg(delta)-2*d == e-d
            assert (e-d+1)%e != 0
print("Laurent degree tests",count,"last residue class tests",4)
