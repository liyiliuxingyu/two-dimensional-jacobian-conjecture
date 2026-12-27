"""Polynomial antidifferentiation in a quadratic function field."""
import sympy as s

x,v,a,b,c,d,e,k,l = s.symbols("x v a b c d e k l")
H = x**5+a*x**4+b*x**3+c*x**2+d*x+e
G = -sum(s.expand(H**2).coeff(x,i)*x**(i-6) for i in range(7,11))
R = s.expand(k+l*x+x*H**2+x**7*(v-G))
B = 0


def operator(q):
    return 2*(v-G)*q.diff(x)-G.diff(x)*q


for i in reversed(range(9)):
    assert s.expand(operator(x**i)).coeff(x,i+3) == 2*i+4
    z = R.coeff(x,i+3)/(2*i+4)
    B += z*x**i
    R = s.expand(R-z*operator(x**i))

assert s.degree(R,x) <= 2
assert s.expand(R+operator(B)-k-l*x-x*H**2-x**7*(v-G)) == 0
assert s.degree(R,v) == 2


def coeff(r,i,j):
    return s.factor(s.expand(r).coeff(x,i).coeff(v,j))


steps = [(2,2,a,-7*a/6),(1,2,b,-3*b/4),(0,2,c,-5*c/14),
         (2,1,e,-6*e/5),(0,0,k,k)]
for i,j,var,expected in steps:
    z = coeff(R,i,j)
    print("remaining coefficient",i,j,z)
    assert z == expected
    R = R.subs(var,0)
print("Necessarily k=0. All exact checks passed.")
