"""Check monomial charts, their generators, and local normalized relations."""
from collections import Counter
import sympy as sp

x,y,w,u,z,h=sp.symbols("x y w u z h")
counts=Counter()

def generators(n,b,gens):
    # All larger monomials reduce by powers of x**n and y**n.
    reachable={(0,0)}
    for degree in range(2*n):
        for i in range(max(degree-n+1,0),min(n,degree+1)):
            j=degree-i
            if any((i-a,j-c) in reachable for a,c in gens):
                reachable.add((i,j))
            assert ((i+b*j)%n==0)==((i,j) in reachable)
            counts["residue_pairs"]+=1
    assert len(reachable)==n
    assert all((i+b*j)%n==0 for i,j in gens)
    assert (n,0) in gens and (0,n) in gens
    counts["groups"]+=1

for n in range(1,81):
    generators(n,-1,[(n,0),(0,n),(1,1)])
    assert x**n*y**n==(x*y)**n
for a in range(41):
    n=2*a+1
    generators(n,a,[(n,0),(1,2),(a+1,1),(0,n)])
    w0,Y0=x**n,y/x**a
    X0,Z0,N0=x*y**2,x**(a+1)*y,y**n
    assert w0*Y0**2==X0 and w0*Y0==Z0
    assert X0**a*Y0==N0 and Z0**2==w0*X0
    assert w0*N0==X0**a*Z0 and Z0*N0==X0**(a+1)
    counts["odd"]+=1

# The affine shift of X in the odd chart does not change the generators.
for a in range(10):
    for f in [0,1,1+w,1+w+w**2]:
        poly=sp.cancel(((u-w*f)**a-u**a)/w)
        assert sp.denom(poly)==1
        assert sp.expand(((u-w*f)**a-u**a)*y-poly*w*y)==0
        counts["translations"]+=1

# Recover numerator coefficients in both local presentations.
for k in range(1,29):
    a=k//2
    for i in range(1,11):
        for j in range(-2,3):
            e=k*i+j
            numer=u**e
            assert (sp.denom(sp.cancel(numer/(u**k)**i))==1)==(j>=0)
            for shift in [0,1]:
                # In the ramified case f^(-1) is affine in g^2.
                lead=sp.Poly((u**2-shift)**i,u)
                assert lead.degree()==2*i and (lead*sp.Poly(u,u)).degree()==2*i+1
                counts["coefficient_orders"]+=1
    assert 2*(k-a) in (k,k+1)
    for v in range(1,k+2):
        if k<=2*v and v+k-1<=2*k-v:
            assert k-v==a
            counts["local_orders"]+=1

# A mixed model with the same type of two charts. This need not be a
# Keller map. E+ has a pole, E- has a polynomial limit in U.
g=u*(u-2)**2
F1=1+w**3
X=3*u+F1
z0=2
Z=w*y-z0
U=(w*y**2-2*z0*y-F1)/3
for i in range(1,6):
    M=g*y
    formula=w*M**2-2*z0*g*M-g**2*X
    assert sp.cancel(formula.subs(u,U))==0
    V=M**i + Z + w**2 + 1
    assert sp.Poly(V,y).degree()==i
    plus=(g*(z+z0))**i + w**i*(z+w**2+1)
    assert sp.expand(plus.subs(z,Z)-w**i*V)==0
    counts["mixed"]+=1
print(sorted(counts.items()))
print("Cyclic monomial generators, coefficient orders, and chart relations only.")
