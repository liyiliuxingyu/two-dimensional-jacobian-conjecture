"""Test the complete family of coset signs at small split primes."""
from itertools import combinations
from math import comb
from sympy import isprime, primitive_root

def check(h,P):
    assert isprime(P) and P>2*h and (P-1)%h==0
    z = pow(int(primitive_root(P)),(P-1)//h,P)
    if (h,P)==(11,23):
        z=2
    U = [pow(z,i,P) for i in range(h)]
    assert len(set(U))==h
    vectors = {a: [pow(a,P*u,P) for u in range(h)] for a in U}
    # Rotating all cosets lets one probe the moments at y=1.
    tot=0
    hist=[0]*h
    for r in range(1,(h-1)//2+1):
        for X in combinations(U[1:],r):
            left = [sum(vectors[a][u] for a in X) for u in range(h)]
            for Y in combinations([b for b in U[1:] if b not in X],r):
                D = [(left[u]-sum(vectors[b][u] for b in Y))%P for u in range(h)]
                def T(j):
                    return sum(D[u]*pow(h-u,j,P) for u in range(h))%P
                jy = next(j for j in range(h) if T(j))
                assert jy>=1
                # Independent rational-function test via derivatives at t=1.
                def coeff(Z,j):
                    return sum(pow(a,j,P)*pow(1-a,-1-j,P) for a in Z)%P
                order = next(j for j in range(2*r-1) if coeff(X,j)!=coeff(Y,j))
                assert order==jy-1
                hist[jy]+=1
                tot+=1
    assert tot==sum(comb(h-1,2*r)*comb(2*r,r) for r in range(1,(h-1)//2+1))
    print("h P at y=1, ordered sign configurations, counts by j_y:",h,P,tot,hist[1:])

for h,P in [(5,11),(7,29),(9,19),(11,23)]:
    check(h,P)

# Explicit high multiplicity and the actual first three moments of J.
h,P,z=11,23,2
X,Y=(3,7,10),(1,4,8)
D=[(sum(pow(z,j*P*u,P) for j in X)-sum(pow(z,j*P*u,P) for j in Y))%P
   for u in range(h)]
moments = [sum(d*(h-i)**j for i,d in enumerate(D))%P for j in range(5)]
assert moments[:3]==[0,0,0] and moments[3]!=0
print("special example at y=1",X,Y,"J",D,"T0..T4",moments)

# Check the integer step for all 1<=r<h/2 up to h=300.
total=0
for h in range(3,301):
    for r in range(1,(h-1)//2+1):
        for a in range(1,h-2*r+1):
            bmax = (2*r-2)//a+2
            if bmax>=3:
                assert (bmax+1)*a<=2*h-4
            total += 1
print("integer triples (h,r,a) up to 300:",total)
