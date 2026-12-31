"""G5652--G5661. Coefficient identities and truncated formal tests only."""
from fractions import Fraction as Q
from sympy import Rational, diff, expand, simplify, sqrt, symbols

x, A, L, w, c, Fp, lam = symbols("x A L w c Fp lam", nonzero=True)
b0,b1,b2,b3,d0,d1,d2,d3 = symbols("b0 b1 b2 b3 d0 d1 d2 d3")
U = b0+b1*x+b2*x**2+b3*x**3
J = diff(U,x)-2*x*(d0+d1*x+d2*x**2+d3*x**3)
rhs = lam*((x+L)**4-4*A*(x+L)**2/w+16*c*A**2/w)
sol = {b1:lam*(L**4-4*A*L**2/w+16*c*A**2/w),
       d0:b2-2*lam*(L**3-2*A*L/w),
       d1:Rational(3,2)*b3-lam*(3*L**2-2*A/w),
       d2:-2*lam*L, d3:-lam/2}
assert expand(J.subs(sol)-rhs)==0
X = (x+L)/sqrt(A)
assert simplify(rhs.subs(lam,w/(Fp*A**Rational(5,2))) -
                (w*X**4-4*X**2+16*c)/(Fp*sqrt(A))) == 0
print("shifted determinant and five coefficient identities matched")
y,t = symbols("y t",nonzero=True)
p = (3*y-y**3)/2
response = (-2*y/(t*(1-y**2))) * (-(1-y**2)**Rational(3,2)/diff(p,y))
assert simplify(response-4*y/(3*t*sqrt(1-y**2))) == 0
assert simplify(diff(y/sqrt(1-y**2), y)/diff(p,y)
                -2/(3*(1-y**2)**Rational(5,2))) == 0
print("two implicit derivatives matched")

def convolution(a,b,N):
    return [sum((a[i]*b[n-i] for i in range(n+1) if a[i] and b[n-i]), Q(0))
            for n in range(N+1)]

def run(r):
    a,v,g,o,m = 3,7,14,1,28
    h,d,P = 4*g*v,g*a,2*v
    N = (m-o)*v
    assert N < h and d%P == 0 and d%5 == 2 and 4*v+a > 8*a
    ft = Q(2)
    C = 2*h*ft
    # Independent input series, not a solution of the global coordinate equations.
    l = [Q(0)]*(N+1)
    l[0],l[P],l[2*P] = Q(2),Q(1),Q(-3)
    if r:
        assert r%P and r+d <= N
        l[r] = Q(-7,3)
    inv = [1/l[0]]
    for n in range(1,N+1):
        inv.append(-sum(l[i]*inv[n-i] for i in range(1,n+1) if l[i])/l[0])
    assert convolution(l,inv,N)==[1]+[0]*N
    powers = [[Q(1)]+[Q(0)]*N]
    for j in range(4):
        powers.append(convolution(powers[-1],inv,N))
    c0,c1,c2,c3 = [[Q(0)]*(N+1) for i in range(4)]
    c3[0],c1[0] = Q(3),Q(9)
    def coeff(j,n):
        s = n-j*d
        return sum((powers[j][i]*c1[s-i] for i in range(s+1) if powers[j][i]),Q(0))
    for n in range(1,N+1):
        c3[n] = C*coeff(4,n)/(2*n)
        c2[n] = -2*C*coeff(3,n)/(h-n)
        c1[n] = C*(3*c3[n]/2-3*coeff(2,n))/(2*h-n)
        c0[n] = C*(c2[n]-2*coeff(1,n))/(3*h-n)
    def first(seq):
        return next((i for i,z in enumerate(seq) if z and i%P), None)
    idx = [first(f) for f in [c0,c1,c2,c3]]
    if r:
        b = r+d
        assert idx[0] == b and all(n is None or b<n for n in idx[1:])
        assert c0[b] == 2*C*c1[0]*l[r]/((3*h-b)*l[0]**2)
    else:
        assert idx == [None]*4
    print("r =",r,"first nonmultiples:",idx)

for r in (None,1,43,85,127,145):
    run(r)
print("synthetic series only, no existence claim")
