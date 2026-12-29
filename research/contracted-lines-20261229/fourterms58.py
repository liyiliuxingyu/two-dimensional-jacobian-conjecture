"""G3315--3327: check lattice indices, inverse rows and valuation profiles.
The finite domains here are regression tests, not an exhaustion of supports.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

assert __debug__
rng = Random(3325)
count = [0, 0]
for _ in range(300):
    m = sp.Matrix([[1]*4]+[[rng.randint(-6,6) for _ in range(4)] for _ in range(3)])
    if m.det() == 0 or len(set(m[3,:])) < 3:
        continue
    k = m[3,:]
    v = m.inv()[:,1:3]
    assert m*v == sp.Matrix([[0,0],[1,0],[0,1],[0,0]])
    for a,b in combinations(range(4),2):
        x,y = sorted(set(range(4))-{a,b})
        assert bool(v[[a,b],:].det()) == bool(k[x]-k[y])
    delta = m[1:,1:]-m[1:,0]*sp.ones(1,3)
    r = gcd(*map(int,delta[2,:]))
    snf = smith_normal_form(delta,domain=sp.ZZ)
    assert abs(m.det()) == abs(snf.det()) == abs(delta.det())
    assert m.det()%r == 0
    count[len(set(k))-3] += 1
assert min(count)>0
print("G3315, G3319: full-rank samples by distinct root exponents (3,4)",*count)


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def scale(t,x):
    return (t*x[0], t*x[1])


def check(v,z,parallel):
    # At most two positive valuations at a time. For a nonsingular
    # pair solve for both coefficients, without imposing a search cap.
    assert any(z)
    tested=0
    for i,x in enumerate(v):
        if (x[0]==0<x[1]) or (x[1]==0<x[0]):
            assert z[i]==0
            tested+=1
    for i,j in combinations(range(4),2):
        if parallel and (i,j)==(2,3):
            continue
        x,y=v[i],v[j]
        d=det(x,y)
        assert d
        for target in ((1,0),(0,1)):
            a,b=F(det(target,y),d), F(det(x,target),d)
            if a>0 and b>0:
                assert a*z[i]+b*z[j]==0
                tested+=1
    return tested


def minimum(x,total):
    return min(F(x[0],total[0]), F(x[1],total[1]))


def endpairs(a,b,h,k):
    d = (a[0]+b[0],a[1]+b[1])
    l = F(h,k-h)
    x,y = minimum(a,d),minimum(b,d)
    v=[a,b,scale(-1-l,d),scale(l,d)]
    z=[x,y,-1-l,l*(x+y)]
    assert -h*z[0]-h*z[1]+(k-h)*z[3]==0
    combined=check(v,z,True)
    v=[scale(-1,d),a,scale(1+l,b),scale(-l,b)]
    z=[-1,x,(1+l)*y,l*(x-1)]
    assert -h*z[0]-h*z[1]+(k-h)*z[3]==0
    separate=check(v,z,True)
    return combined,separate


totals=[0,0,0,0]
rays=list(product(range(5),repeat=2))
for a,b in product(rays,repeat=2):
    if not det(a,b):
        continue
    d=(a[0]+b[0],a[1]+b[1])
    for h,k in combinations(range(1,7),2):
        u,v=endpairs(a,b,h,k)
        totals[0]+=u
        totals[1]+=v
        w=F(h,k)
        for x,y,z in [(a,b,scale(-1,d)),(scale(-1,d),a,b)]:
            s=[x,y,scale(w,z),scale(1-w,z)]
            totals[2]+=check(s,[minimum(t,d) for t in s],True)
    for c in rays:
        if not det(a,c) or not det(b,c):
            continue
        e=(d[0]+c[0],d[1]+c[1])
        if any(det(t,e)==0 for t in [a,b,c]):
            continue
        s=[a,b,c,scale(-1,e)]
        totals[3]+=check(s,[minimum(t,e) for t in s],False)
assert min(totals)>0
print("G3322--3324: tested axial profiles (two end cases, internal, distinct)",*totals)
assert minimum((1,0),(1,1))+minimum((0,1),(1,1)) != minimum((1,1),(1,1))
print("G3327: uncorrected combined-marker rule fails as expected")
