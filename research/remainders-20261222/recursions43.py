"""G1589-1600. Symbolic checks for general indices, without expanding H."""
from sympy import Function, Matrix, Symbol, symbols, expand, factor, cancel


def same(x, y=0):
    assert cancel(x-y)==0, factor(x-y)


s,w,x,N,m,d,a,e,f,h,i,k,t,r,p,j = symbols("s w x N m d a e f h i k t r p j")
u31 = -N*h+N*(N+1)*m*d
A = 1-N*m*s+(a-N*d*w)*s**2+(t+u31*w)*s**3
V1 = m
V2 = d*w + e + f/w
V3 = h*w + i + k/w
# Formal binomial Taylor coefficients of (V/w)^x, up to order three.
delta=V1*s+V2*s**2+V3*s**3
coeff = expand(A*(1+x*delta+x*(x-1)*delta**2/2+x*(x-1)*(x-2)*delta**3/6))
B2 = expand(coeff.coeff(s,2))
B3 = expand(coeff.coeff(s,3))
P2,P3 = (b.coeff(w,0) for b in (B2,B3))
same(B2, d*(x-N)*w+P2+f*x/w)
same(B3, (x-N)*(h+m*d*(x-N-1))*w+P3+x*(k+(x-1-N)*m*f)/w)
same(P2.coeff(x,2),m**2/2)
same(P3.coeff(x,3),m**3/6)
def row(b,j0):
    return [b.coeff(w,-r0).subs(x,j0+r0) for r0 in (-1,0,1)]
M,LW = row(B2,j), row(B3,j)
scale = h/d + m*(j-N-2)
out = [cancel(q-scale*l) for q,l in zip(LW,M)]
chi = k+(2*m-h/d)*f
L = expand(out[1])
same(out[0])
same(out[2],chi*(j+1))
same(L.coeff(j,3),-m**3/3)
print("G1599 check: cubic leading coefficient",factor(L.coeff(j,3)),
      "right multiplier",factor(out[2]))
# Direct determinant of three consecutive slots at j-1,j,j+1.
c,b,z,v,F,G = symbols("c b z v F G")
det = Matrix([[d*(j-1-N),v,f*(j+1)], [0,F,c*(j+1)], [G,c*j,0]]).det()
same(det, (j+1)*(G*(c*v-f*F)-d*c**2*j*(j-1-N)))
# The text uses multiplication, not division by j+1.
equation = ((d*(j-1-N)*b+v*z+f*(j+1)*r)*G*c
            - (F*z+c*(j+1)*r)*G*f-(G*b+c*j*z)*d*(j-1-N)*c)
same(equation, z*(G*(c*v-f*F)-d*c**2*j*(j-1-N)))
print("G1600 elimination o.k. including j=-1; degrees 6 or 5 from cubic and quadratic")
# G1598: compare the derivative in the exceptional branch.
Y = Function("Y")(w)
n = Symbol("n")
a2, v2, v3 = a-N*d*w, d*w**2+e*w+f, i*w+k
Y2 = a2*Y+v2*Y.diff(w)+n**2*Y.diff(w,2)/2
Y3 = t*Y+(v3+n*a2)*Y.diff(w)+n*v2*Y.diff(w,2)+n**3*Y.diff(w,3)/6
same(Y3-n*Y2.diff(w), (t-n*a2.diff(w))*Y+(v3-n*v2.diff(w))*Y.diff(w)-n**3*Y.diff(w,3)/3)
print("G1598 derivative cancellation o.k.")
# Confirm the family identities, using only polynomial algebra.
K = Symbol("K")
B = K*N+1
p0 = K*(N-2)-1
same(N*(B-K)-B, (p0+2)*N-1)
same(B-(p0+2), 2*K)
same(K*(N-2), p0+1)
print("G1595 and G1600: J=(p+2)N-1, terminal numerator 2K")
