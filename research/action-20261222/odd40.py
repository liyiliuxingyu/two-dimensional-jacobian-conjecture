"""G1314, G1318–1322. Exact symbolic checks, no numerical root finding."""
from itertools import combinations
import sympy as s

x,y,z,w,h,A,B,C,D,k,m,r,t=s.symbols('x y z w h A B C D k m r t')
roots=[x,y,z,w]
def es(a,i):
    return sum(s.prod(sub) for sub in combinations(a,i))

e=[es(roots,i) for i in range(5)]
E=[es([u*u for u in roots],i) for i in range(5)]
assert s.expand(E[1]-e[1]**2+2*e[2])==0
assert s.expand(E[2]-e[2]**2+2*e[1]*e[3]-2*e[4])==0
assert s.expand(sum(u**3 for u in roots)-e[1]**3+3*e[1]*e[2]-3*e[3])==0
print("two elementary symmetric recurrences and third Newton sum")
# Reciprocal chart, for one root at a time, with arbitrary independent roots.
def der(a):
    return s.prod(a[0]-b for b in a[1:])
def logder(a):
    return 2*sum(1/(a[0]-b) for b in a[1:])
recip=[h/u for u in roots]
assert s.cancel(der(recip)+h**3*der(roots)/(x*x*e[4]))==0
assert s.cancel(h*logder(recip)-6*x+x*x*logder(roots))==0
assert s.cancel(recip[0]*logder(recip)/der(recip)*h**3/e[4]+
                6*x**2/der(roots)-x**3*logder(roots)/der(roots))==0
assert s.cancel(sum(u[0]**2/der(u) for u in
                    [roots[i:]+roots[:i] for i in range(4)]))==0
print("reciprocal interpolation and vanishing moment")
G=t**4+A*t**3+B*t**2+C*t+D
H=G.diff(t)
quot=s.cancel((H.subs(t,x)-H.subs(t,y))/(x-y))
assert s.expand(quot-(4*(x*x+x*y+y*y)+3*A*(x+y)+2*B))==0
print("derivative quotient",quot)
# Truncated multiplication, with symbolic odd integers k and m.
P=1+r*t+r*(r-1)*t**2/2
Q=sum(s.binomial(k,j)*(P-1)**j for j in range(3))
R=sum(s.binomial(m,j)*t**j for j in range(3))
err=s.expand_func(s.rem(Q*R-1,t**3,t))
assert s.cancel(err.subs(r,-m/k))==0
print("remote center Taylor error divisible by t^3")
# Necessary contradictions from exact integer valuation bounds used in G1322.
assert all(min(2*a,1+b)>=2 and min(2*b,1+a+c)>1
           for a in range(2,6) for b in range(1,5) for c in range(4))
print("finite recurrence check; general inequalities in Action.lean")
