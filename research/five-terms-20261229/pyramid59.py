"""SymPy and exact finite samples for G3376--G3390."""
from fractions import Fraction
from itertools import combinations, product
from math import prod
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

u,v,x,y,t,a,b,c,d,h = s.symbols("u v x y t a b c d h")
M = s.Matrix([[u*u-u,u*v],[u*v,v*v-v]])
assert s.expand(M.det()-u*v*(1-u-v)) == 0
p,q,r,w = s.symbols("p q r w")
F = 1-u-v + u*s.exp(x)+v*s.exp(y)-s.exp(u*x+v*y)
assert F.subs({x:0,y:0})==0
for variable in (x,y):
    assert s.diff(F,variable).subs({x:0,y:0})==0
assert s.hessian(-F,(x,y)).subs({x:0,y:0})==M
print("Circuit Hessian and determinant: exact.")

# Ordinary Taylor expansion at a vertical tangent of a node.
X = -b*t**2/(2*a)
G = a*x*y+c*x*x/2+b*y**3/6+d*x*y*y+h*x*x*y
def check(form, order, expected):
    f = s.expand(form.subs({x:X,y:t}))
    assert all(s.cancel(f.coeff(t,i))==0 for i in range(order))
    assert s.cancel(f.coeff(t,order)-expected)==0
check(G,3,-b/3)
check(s.diff(G,x),1,a)
check(s.diff(G,y,2),1,b)
check(s.diff(G,y),3,-d*b/a)
print("Vertical tangent: X quadratic, G cubic, Gx and Gyy linear.")

def interpolate(k):
    # Four distinct abscissae. Moment kernel to order two.
    m = [Fraction(1,prod(x-y for y in k if y!=x)) for x in k]
    moments = [sum(mi*xi**j for mi,xi in zip(m,k)) for j in range(5)]
    assert moments[:4] == [0,0,0,1]
    # All families below are genuine quadratics, sampled, not classified by sampling.
    for A,B,C in [(1,-2,0),(-3,2,5),(4,1,-3)]:
        a = [A*x*x+B*x+C for x in k]
        assert sum(mi*ai for mi,ai in zip(m,a))==0
        assert sum(mi*xi*ai for mi,ai,xi in zip(m,a,k))==A
        for i,j,l in combinations(range(4),3):
            gap=(k[l]-k[j])*a[i]+(k[j]-k[i])*a[l]-(k[l]-k[i])*a[j]
            assert gap==A*(k[j]-k[i])*(k[l]-k[j])*(k[l]-k[i])

sets = list(combinations(range(-5,11),4))
for k4 in sets:
    interpolate(k4)
print("Moment kernels:",len(sets),"quadratic tests:",3*len(sets))

# Compare the four leading weights using an independent search for integer shifts.
def common_weights():
    tested = matches = 0
    for p,q in product(range(1,19),repeat=2):
        bound = (3*(p+q)-1)//4
        if max(p,q)>bound:
            continue
        for A,B,C,D in product(range(1,5),repeat=4):
            if max(C,D)*q>bound:
                continue
            for i,j,k,m in combinations(range(7),4):
                tested += 1
                shift = Fraction((C-D)*q,k-j)
                if len({A*p+i*shift,C*q+j*shift,D*q+k*shift,B*p+m*shift})==1:
                    assert not shift and C==D and A==B
                    matches += 1
    print("Cross weights:",tested,"equal:",matches)

common_weights()
# Degree recurrence, starting from the upper bound at the first stage.
for S in range(40):
    for L in range(S+1):
        x = -L
        for j in range(1,12):
            assert x == (j-1)*S-j*L
            if x>=0:
                assert j*L<=(j-1)*S
            x=max(0,x+S)-L
print("Upper recurrence for j=1..11 checked for S=0..39.")
