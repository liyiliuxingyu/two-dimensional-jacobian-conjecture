"""G6848--6867. Formal signs, moment precision and independent polynomial models."""
from fractions import Fraction as F
from math import gcd
import sympy as sp

y,w,z=sp.symbols("y w z")
P=y*(y-1)
R=(y**3/3-y**2/2)/P
assert sp.cancel(sp.diff(R,y)+sp.diff(P,y)*R/P-1)==0
assert sp.limit((y-1)*R,y,1)==-sp.Rational(1,6)
print("Negative width model has an actual pole with residue -1/6")

cnt=0
for B in range(2,85):
    for h in range(1,B):
        if B%h:
            continue
        for m in range(1,B+1):
            assert (h*m%B==0)==(m%(B//h)==0)
            for j in [h,h-B,h-2*B]:
                assert gcd(B,j)==h
                assert (j*m%B==0)==(m%(B//h)==0)
            cnt+=1
print("Nonpositive-width multiplicity checks",cnt)

def newton(s):
    f=[sp.Integer(1)]
    for h in range(1,len(s)):
        f.append(sp.expand(-sum(s[j]*f[h-j] for j in range(1,h+1))/h))
    return f
def high(expr):
    terms=sp.expand(expr).as_ordered_terms()
    return max((t.as_powers_dict().get(w,0) for t in terms if t!=0),default=-sp.oo)
def pos(expr):
    return sum(t for t in sp.expand(expr).as_ordered_terms()
               if t.as_powers_dict().get(w,0)>=0)

runs=0
for n in range(2,7):
    for d in range(1,4):
        B=n+d
        # Distinct non-symmetric directions, independent tails of order 1-B.
        centers=[(i+1)*w+i*i-3 for i in range(n)]
        for p in (2,3):
            roots=[b+(i+2*j-3)*w**(1-B) for i,b in enumerate(centers)
                   for j in range(p)]
            roots.extend((k+2)*w**(1-B) for k in range(d*p))
            sums=[0]+[sp.expand(sum(a**j for a in roots)/p)
                      for j in range(1,n+1)]
            real=newton(sums)
            jets=newton([0]+[pos(h) for h in sums[1:]])
            poly=sp.Poly(sp.prod(z-a for a in centers),z)
            for h in range(1,n+1):
                assert high(real[h]-jets[h])<=h-B
                assert sp.expand(jets[h]-poly.nth(n-h))==0
                runs+=1
print("Newton coefficient recovery with independent direction shifts",runs)

def psum(f,j):
    p=sp.Poly(f,z)
    assert p.LC()==1
    deg=p.degree()
    s=[0]
    for h in range(1,j+1):
        s.append(sp.expand(-h*p.nth(deg-h)-
               sum(p.nth(deg-i)*s[h-i] for i in range(1,h))))
    return s
rows=0
for e in range(3,10,2):
    n=2*e
    for p in (2,3):
        A=w**(e-1)+w+1
        C=w**(2*e)+w+2
        G=z**(2*e)+A*z**e+C
        H=z**2*G
        f=H**p+2*H-1
        s=psum(f,2*e)
        assert all(s[j]==0 for j in range(1,2*e) if j%e)
        assert sp.expand(-s[e]/(p*e)-A)==0
        assert sp.expand(((s[e]/p)**2/e-s[2*e]/p)/(2*e)-C)==0
        assert A!=0 and sp.degree(A,w)<e
        rows+=1
print("Two-orbit polynomials without extra global symmetry",rows)

cases=0
for e in range(3,92,2):
    for p in range(e,701,e):
        for q in range((e+1)//2,701,e):
            if gcd(p,q)>1:
                continue
            a=F(2*e,2*(p+q)-1)
            k=p*a
            lam=e-a/2
            assert 0<k<e and e*lam>e+2
            assert k+q*a+lam==2*e
            for j in (e,2*e):
                assert -j*lam<=j-2*e-2
            cases+=1
print("Second-row width and strict inequalities",cases)
print("All samples are auxiliary. The polynomial models do not assert a Keller mate.")
