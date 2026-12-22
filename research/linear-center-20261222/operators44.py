"""Check the differential-operator calculation without an ansatz for v_i."""
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

w,z=s.symbols("w z")
def f(name):
    return s.Function(name)(w)

a,b,c,v,r,u,Y=map(f,("a","b","c","v","r","u","Y"))
D=lambda t:s.diff(t,w)
A=1+a*z+b*z**2+c*z**3
q=v*z+r*z**2+u*z**3
image=s.expand(A*sum(q**i*s.diff(Y,w,i)/s.factorial(i) for i in range(4)))
L1,L2,L3=[image.coeff(z,i) for i in (1,2,3)]
assert s.expand(L2-v**2*D(D(Y))/2-(r+a*v)*D(Y)-b*Y)==0
assert s.expand(L3-v**3*D(D(D(Y)))/6-(v*r+a*v**2/2)*D(D(Y))
                -(u+a*r+b*v)*D(Y)-c*Y)==0
sq=s.Poly(image,z)**2
assert s.expand(sq.nth(3)-2*Y*L3-2*L1*L2)==0

W=4*r+a*v-2*v*D(v)
M=s.expand(3*v*L3-v**2*D(L2)-W*L2)
R,S=M.coeff(D(Y)),M.coeff(Y)
assert s.expand(M-R*D(Y)-S*Y)==0
assert s.expand(R-3*v*(u+a*r+b*v)+v**2*(D(r+a*v)+b)+W*(r+a*v))==0
assert s.expand(S-3*v*c+v**2*D(b)+W*b)==0
print("Taylor coefficients, square, differential order and two coefficients passed.")

# Reduce the actual coefficients before renaming R,S.
token=s.Dummy("v")
R0=R.xreplace({v:token}).subs(token,0)
S0=S.xreplace({v:token}).subs(token,0)
assert s.expand(R0+4*r**2)==s.expand(S0+4*r*b)==0
assert s.expand(-r*S0*R0+b*R0**2)==0
print("Numerator divisible by v without dividing by R or v2.")
R,S=f("R"),f("S")
chi=-S/R
C=v**2*(D(chi)+chi**2)/2+(r+a*v)*chi+b
numerator=v**2*(S*D(R)-R*D(S)+S**2)/2-(r+a*v)*S*R+b*R**2
assert s.cancel(R**2*C-numerator)==0
eps=f("eps")
assert s.expand((v**2*(D(chi+eps)+(chi+eps)**2)/2+(r+a*v)*(chi+eps)+b)
                -C-v**2*(D(eps)+2*chi*eps+eps**2)/2-(r+a*v)*eps)==0
print("Riccati denominator and error passed.")

# Check the top-degree cancellation and the strict numerical inequalities
# in the weakest admissible cases separately.
for h,n in ((0,6),(1,6),(2,7)):
    second=h-n
    third=second-1
    distance=max(2+third,4+second-1,3+second)-6-n
    assert distance==h-2*n-3
    assert 12+max(h-2*n,4+distance-1,3+distance)<2
    assert n+distance+1<=-n
    print("h",h,"first N",n,"upper degree of numerator",12+h-2*n)
print("Uncovered boundary at N=6 h=2",12+2-2*6)
