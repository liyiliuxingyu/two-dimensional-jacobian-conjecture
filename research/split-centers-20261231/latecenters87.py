"""Verify the correction, local distances, cyclic subsets, and cubic trace."""
from itertools import combinations
from sympy import (symbols, Poly, expand, cancel, invert, rem, resultant,
                   factor, QQ, LC, diff, Matrix)

a, y, r, t, p, b, z = symbols("a y r t p b z")
# r=a*y, a=omega.  p represents a fourth root of 5.
F = r**5 - 5*a**3*r + 4*a**3
L = a*y - a**2*y**5/5 - QQ(4,5)
H = a**2*y**5/5 - a*y**3/3 - QQ(1,5) + QQ(1,3)
N = a*y**3 - 3*a*y + 2
D = 3*a*(1-a*y**4)
assert expand(5*a**3*L.subs(y,r/a)+F) == 0
assert cancel(H+N/3+L)==0 and expand(D-3*diff(L,y))==0
I = resultant(a**2*y**5-5*a*y+4,D*t-N,y)
assert Poly(I,t).nth(4)==0
assert expand(LC(Poly(I,t))-62208*a**10*(a**3-1))==0
print("five simple roots: denominator product verified; correction trace = 0")
G = r**5 - 5*b**5*r + 4*b**5
assert expand(G.subs(r,b)-5*b**5*(1-b))==0
Q = cancel((G.subs(r,r+p*z)-G)/(5*p*z))
assert expand(Q - (r**4-b**5+2*r**3*p*z+2*r**2*p**2*z**2
                  +r*p**3*z**3+p**4*z**4/5))==0
assert cancel((b**4*(b-1))**5/(b**5*(b-1))**4 - (b-1))==0
print("v(5)=1: two leading residues and twentieth power ratio verified")
counts={}
for k in range(1,5):
    vals=[]
    for S in combinations(range(5),k):
        M=Matrix(5,5,lambda i,j:int((j-i)%5 in S))
        vals.append(abs(M.det()))
    assert set(vals)=={k}
    counts[k]=(len(vals),k)
print("cyclic subset size: (number, absolute determinant)",counts)
C=r**3+2*r**2+3*r+4
assert expand((r-1)**2*C-F.subs(a,1))==0
assert Poly(C,r,domain=QQ).is_irreducible
T=QQ.frac_field(a)
def red(f):
    return rem(f,C,r,domain=T).as_expr()
D1=3*a*(1-r**4)
assert red(r*(1-r**4)-4*(1-r))==0
U=red((a*r**3-3*r+2)*invert(D1,C,r,domain=T))
coeff=[Poly(U,r,domain=T).nth(i) for i in range(3)]
trace=3*coeff[0]-2*coeff[1]-2*coeff[2]
assert cancel(trace-(a-1)/(3*a))==0
print("cubic correction:",factor(U))
print("cubic trace:",factor(trace))
print("Polynomial identities only. No existence test for Keller maps.")
