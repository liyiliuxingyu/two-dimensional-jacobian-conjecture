"""Symbolic identities for G6692--G6705. No Keller pair is assumed."""
import sympy as S
from itertools import product

x,r,w,z,b,A,T = S.symbols('x r w z b A T')
def zero(e):
    assert S.cancel(e) == 0, e

def B(j,s):
    return s*sum(S.binomial(2*i,i)*(1-s*s)**i/4**i for i in range(j))

def k(j):
    return (2*j-1)*S.binomial(2*j-2,j-1)/4**(j-1)

# Lagrange interpolation, with arbitrary integer roots
for a in range(2,46):
    R = [(i+1)**2+2*i for i in range(a)]
    H = [1/S.prod(S.Integer(t-y) for y in R if y!=t) for t in R]
    for j in range(a):
        assert sum(t**j*h for t,h in zip(R,H)) == int(j==a-1)
print("Trace and all lower moments: 44 sets of distinct roots")

# x is a square root of A-b; D = d/dr + (r/x)d/dx.
for j in range(2,20):
    f = S.Poly(B(j,w), w, domain=S.QQ)
    zero(f.diff().as_expr()-k(j)*(1-w**2)**(j-1))
    for eps in [-1,1]:
        rem=(f-S.Poly(eps,w,domain=S.QQ)).rem(S.Poly((w-eps)**j,w,domain=S.QQ))
        assert rem.is_zero
    # B_j(r/x) = N/x^(2j-1). Clear denominators before expanding.
    N=sum(f.nth(i)*r**i*x**(2*j-1-i) for i in range(2*j))
    zero(x*x*N.diff(r)+r*x*N.diff(x)-(2*j-1)*r*N-k(j)*(x*x-r*r)**j)
for i in range(19):
    I=sum(S.binomial(i,j)*z**(i-j)*r**(2*j+1)/(2*j+1) for j in range(i+1))
    P=I.subs(z,A-r*r).expand()
    zero(P.diff(r)+2*r*P.diff(A)-A**i)
    assert S.degree(P,r)==2*i+1
print("18 paired Hermite kernels, both signs; 19 odd corrections")

# G6704. Use the polynomial numerator, including subordinate principal terms.
count = 0
for delta,m,l,n in product([1,-3,5],range(2,7),range(2,7),range(4)):
    a=S.Poly(x**2+delta,x,domain=S.QQ)
    c=S.Poly(x**2-delta,x,domain=S.QQ)
    y=S.Poly(x,x,domain=S.QQ)
    N=(a**2+12*y**2)**n*a**(2*m+1)*c**(2*l+1)
    for D,E,M,L,sig in [(a,c,m,l,1),(c,a,l,m,-1)]:
        for j in range(2,M+1):
            N+=sig*k(j)*y**(2*n)*(2*y)**(2*j+1)*D**(2*M-2*j)*E**(2*L+1)
    assert N.nth(0)!=0 and N.nth(1)==0
    assert N.degree()==4*(n+m+l+1)
    assert N.gcd(a*c).degree()==0
    assert N.sqf_part().degree()>1
    count+=1
print("Cleared two-pair numerators at two disjoint pairs of special points:",count)
