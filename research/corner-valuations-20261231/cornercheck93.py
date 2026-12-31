"""Finite test of a corner expansion in an abstract one-place example."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import product

from sympy import Poly, resultant, symbols

U,V,x=symbols("U V x")
n=6
B={10:F(1),7:F(1),5:-F(2,3),2:-F(1,6)}
# U=x^6+x, V=x^4+x. Invert using x=Z*(1+O(Z^-5)).
# A Laurent dictionary is indexed by exponents of Z,W, in that order.

def add(*terms):
    out=defaultdict(F)
    for f in terms:
        for a,c in f.items():
            out[a]+=c
    return {a:c for a,c in out.items() if c}

def times(f,g):
    out=defaultdict(F)
    for (r,i),c in f.items():
        for (s,j),d in g.items():
            out[r+s,i+j]+=c*d
    return {a:c for a,c in out.items() if c}

one={(0,0):F(1)}

def power(f,d):
    acc=one
    for _ in range(d):
        acc=times(acc,f)
    return acc

def scale(f,d):
    return times(f,{(0,0):F(d)})

def deg(f,rho):
    p,q=rho.numerator,rho.denominator
    return F(max(r*q+p*j for r,j in f),q)

def lead(f,rho):
    v=deg(f,rho)
    p,q=rho.numerator,rho.denominator
    target=int(v*q)
    return {a:c for a,c in f.items() if a[0]*q+p*a[1]==target}

u={(n,0):F(1)}
v=add({(j-n,0):d for j,d in B.items()},{(-n,1):F(1)})
t={(1,0):F(1),(-4,0):-F(1,6),(-9,0):-F(1,24)}
# Verify the truncation. A remainder O(Z^-9) in x could change
# the constant term of UV, hence the second correction is needed.
err=add(power(t,6),t,scale(u,-1))
assert deg(err,0)<=-9
uv=times(u,add(power(t,4),t))
assert {j:c for (j,i),c in uv.items() if j>=0}==B

T=Poly(resultant(x**6+x-U,x**4+x-V,x),V,U)
assert T.degree(V)==6 and T.LC()==1
assert T.as_expr().subs({U:x**6+x,V:x**4+x}).expand()==0
def subst(f):
    return add(*(scale(times(power(u,a),power(v,b)),F(int(c.p),int(c.q)))
                 for (b,a),c in f.terms()))

t0=subst(T)
k=4*10+7-36
assert k==11 and deg(t0,0)==11
assert max(r for r,i in t0 if i==0)<k
assert set(lead(t0,F(1,3)))=={(k,1)}
print("n, k, leading coefficient:",n,k,t0[k,1])
print("one-place equation",T.as_expr())
# Distances: four rotations differ at exponent 10, one at 7.
e=subst(Poly(V**3-U**2,V,U))
assert deg(e,0)==deg(e,1)==9
ap=[4*i+9*j for i,j in product(range(3),range(2))]
assert len(set(s%n for s in ap))==n
assert max(ap)-n==k
def inside(x):
    return any(x>=s and (x-s)%n==0 for s in ap)
assert all(inside(d)!=inside(k-d) for d in range(-80,81))
print("gaps",[d for d in range(k+1) if not inside(d)])
basis={}
@lru_cache(None)
def base(b,d,j):
    return times(power(v,b),times(power(e,d),power(t0,j)))
for a,b,d,j in product(range(6),range(3),range(2),range(4)):
    s=6*a+4*b+9*d
    assert (s,j) not in basis
    basis[s,j]={(z+6*a,i):c for (z,i),c in base(b,d,j).items()}
weights=[F(0),F(1,20),F(1,7),F(1,3),F(1,2),F(2,3),F(1)]
for (s,j),f in basis.items():
    for w in weights:
        assert deg(f,w)==s+(k+w)*j
        if 0<w<1:
            assert set(lead(f,w))=={(s+k*j,j)}
# Force ties at every possible rational slope in this j range.
by_weight=defaultdict(list)
for s,j in basis:
    for w in weights:
        by_weight[w,s+(k+w)*j].append((s,j))
counts=defaultdict(int)
for (w,r),pairs in by_weight.items():
    if len(pairs)>1:
        f=add(*(scale(basis[p],(-1)**i) for i,p in enumerate(pairs)))
        assert deg(f,w)==r
        counts[w]+=1
print("basis, weights, tie classes",len(basis),len(weights),sum(counts.values()))
print("ties by weight",[(str(w),counts[w]) for w in weights])
print("Formal substitution only. No polynomial Keller pair is used.")
