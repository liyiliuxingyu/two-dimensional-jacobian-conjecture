"""Quartic pair orbits, discriminants and coprime order indices over Q[x,y]."""
from itertools import combinations
from sympy import I, discriminant, expand, gcd, resultant, simplify, symbols

x,y,z,T = symbols("x y z T")
f = z**4-x
opp = x-1
adj = x**2+4*x*y**4-8*x*y**2+2*x+1
theta = z+y*z**2+z**3
eta = y*z+z**2+z**3
index2 = (x-y**2)*(x**2+2*x*y**2-8*x*y+4*x+y**4)

def check(value, index):
    h = resultant(f,T-value,z)
    assert expand(discriminant(h,T) + 256*x**3*index**2)==0

check(theta,opp*adj)
check(eta,index2)
assert gcd(opp*adj,index2) == 1
assert expand(discriminant(adj,x)-16*y**2*(y**2-2)*(y**2-1)**2)==0
assert expand(theta-theta.subs(z,-z)-2*z*(1+z**2))==0
adj_difference = ((theta-theta.subs(z,I*z))/z).expand()
ratio = simplify(resultant(f,adj_difference,z)/adj)
assert ratio.is_number and ratio != 0

pairs = set(combinations(range(4),2))
orbits = []
while pairs:
    a,b = min(pairs)
    orbit = {tuple(sorted(((a+j)%4,(b+j)%4))) for j in range(4)}
    orbits.append(len(orbit))
    pairs -= orbit
assert sorted(orbits)==[2,4]
print("quartic orbit sizes 2,4; discriminant exponents 3,2,2; gcd of indices 1")
