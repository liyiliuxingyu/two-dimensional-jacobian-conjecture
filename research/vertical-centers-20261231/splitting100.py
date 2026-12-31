"""Local tame base change. Compare orbit enumeration with gcd formulas."""
from math import gcd
from sympy import Rational, binomial, cancel, diff, expand, symbols

def step(s,e,g,r):
    assert s%g==0 and gcd(e,g)==1
    delta = gcd(s,r)
    a,b = s//delta,r//delta
    c = gcd(g,a)
    j = g//c
    l = delta//j
    assert l == gcd(delta,s//g) and l*j == delta
    assert gcd(b*e,c)==1 and a%c == 0
    assert l*a*j==s and l*b*j==r and c*j==g
    return a,b*e,c,j,l

cases = towers = 0
for s in range(1,51):
    for g in range(1,s+1):
        if s%g:
            continue
        for e in range(1,10):
            if gcd(e,g)!=1 or (e==1 and g!=1):
                continue
            for r in range(1,25):
                a,en,c,j,l = step(s,e,g,r)
                delta=gcd(s,r)
                b = r//delta
                # Branch label lambda is permuted by multiplication by eta^a.
                shift = s//g
                orbits = {frozenset((i+t*shift)%delta for t in range(g))
                          for i in range(delta)}
                assert len(orbits)==l and {len(o) for o in orbits}=={j}
                fixed = [t for t in range(g) if (shift*t)%delta==0]
                assert len(fixed)==c
                assert {(-e*t)%g for t in fixed} == {(k*g//c)%g for k in range(c)}
                if en==1:
                    assert e==1 and s%r==0 and l==r and j==1
                cases+=1
                for v in (1,2,3,4,6,7,10,11):
                    A,E,G,J,L=step(a,en,c,v)
                    assert (A,E,G,j*J,l*L)==step(s,e,g,r*v)
                    towers+=1
print(f"Orbit and inertia checks: {cases}; two-stage comparisons: {towers}")
for r in (4,6,12):
    print("s=12 e=5 g=6 r=",r," => s' e' g' j l",step(12,5,6,r))

x=symbols('x')
# T^r=f(x)-f(0), T chosen by binomial series. These are formal tests only.
count = 0
for r in (1,2,3,4,5):
    f = x**r*(1+x)
    fp = diff(f,x)
    for k in range(r+1,r+9):
        # principal part of f' T^(-k), with T=x(1+x)^(1/r)
        jet = sum(binomial(-Rational(k,r),i)*x**i for i in range(k-r+2))
        q = expand(fp*x**(-k)*jet)
        pp = sum(q.coeff(x,i)*x**i for i in range(r-1-k,0))
        assert pp.coeff(x,-1)==0 and pp.coeff(x,r-1-k)==r
        assert cancel(q-pp).is_polynomial(x)
        primitive = r*Rational(1,r-k)*x**(r-k)*sum(
            binomial(Rational(r-k,r),i)*x**i for i in range(k-r+1))
        assert cancel(diff(primitive,x)-pp)==0
        count+=1
print(f"Principal parts from direct substitution and primitives: {count}")
