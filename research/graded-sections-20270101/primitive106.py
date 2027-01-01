"""Exact checks for G7128--7147. No global existence assumptions in the samples."""
from fractions import Fraction as Q
from math import gcd
from itertools import product
import sympy as sp

cases = [0,0,0]
for A in range(5,59):
    for s in range(2,A):
        if gcd(s,A)!=1:
            continue
        R = pow(A,-1,s)
        c = (R*A-1)//s
        for k in range(s//R+1):
            ell = s-k*R
            if not ell:
                continue
            C = A-k*c
            assert ell*c == R*C-1 and gcd(C,ell)==1
            for den in range(1,20):
                if (R*den)%ell:
                    continue
                w = R*den//ell
                if C*w+den-1==den*(c+1):
                    assert (den,w)==(ell,R)
                    cases[0]+=1
            if R%ell==0:
                assert ell==1 and C*R==c+1
                cases[1]+=1
            if k:
                cases[2]+=1
print("Branch equations, ordinary values and strict slopes", *cases)

def local(power, a, b):
    # Coefficient of Z^power in (1+Z/a)^(-b)
    x = Q(1)
    for j in range(power):
        x *= -(b+j)/(j+1)/a
    return x

two = sector = 0
for h in range(1,17):
    for t in [Q(1,5),Q(2,3),Q(1),Q(9,4),Q(7)]:
        for d in [-7,1,5]:
            assert local(h-1,d,t)
            two += 1
        for u in [Q(1,3),Q(2),Q(5,2)]:
            val = sum(local(j,1,t)*local(h-1-j,3,u) for j in range(h))
            assert val and (val>0)==(h%2==1)
            sector += 1
        assert local(1,1,t)+local(1,-1,t)==0
print("Two-root residue checks", two, "common-ray checks", sector)

z = sp.symbols("z")
def obstruction(order):
    # The derivative of H/D has denominator D^2 before cancellation.
    D = sp.prod((z-j)**(e-1) for j,e in enumerate(order))
    deg = sp.degree(D,z)
    cols = [sp.Poly(sp.diff(z**j,z)*D-sp.diff(D,z)*z**j,z)
            for j in range(deg)]
    mat = sp.Matrix([[c.nth(i) for c in cols] for i in range(2*deg)])
    target = sp.Poly(sp.prod((z-j)**(e-2) for j,e in enumerate(order)), z)
    rhs = sp.Matrix([target.nth(i) for i in range(2*deg)])
    return mat.rank() == mat.row_join(rhs).rank()
primitive = 0
for n in range(1,4):
    for order in product(range(2,5),repeat=n):
        assert obstruction(order)==(n==1)
        primitive += 1
print("Exact primitive linear systems", primitive)

profiles = gaps = 0
for N in range(1,31):
    for s in range(1,33):
        if gcd(s,N)!=1:
            continue
        q,R = divmod(N,s)
        for K in range(1,32):
            allowed = [j for j in range(K*N) if (K*N-j)%s==0]
            assert len(allowed)==K*q+K*R//s
            profiles += 1
        if q==0:
            K = (s+N-1)//N
            assert 0<=K*N-s<N and (K-1)*N<s
            assert (K*N==s)==(N==1)
            assert [(a,j) for a in range(0,K) for j in range(0,s+1)
                    if (j-N*a)%s==0 and j-N*a<=0]==[(a,N*a) for a in range(K)]
            gaps += 1
print("All-slice checks", profiles, "first short layers", gaps)
print("Finite local calculations are separate from the geometric arguments.")
