"""G1833 ff. Modular frequency orbits and an exact integral cyclotomic determinant."""
from itertools import permutations
from math import gcd, lcm

def orbit(c, u):
    k = 2*c-1
    D = 2*(c-1)**2-1
    assert gcd(D,u)==1
    I = {0}
    for j in range(1,k+1):
        w = j
        while w not in I:
            I.add(w)
            w = (u*w)%D
    missing = sorted(set(range(D))-I)
    bad = [i for i in missing if (-i)%D not in I]
    run = D if not missing else max((b-a-1)%D for a,b in zip(missing,missing[1:]+missing[:1]))
    return missing, bad, run

for c in range(6,11):
    missed,bad,run = orbit(c,2*c-3)
    print("c",c,"missing",missed,"opposite also missing",bad,"longest run",run)
    if c<10:
        assert not bad
    else:
        assert missed==list(range(23,161,23))

assert len({pow(17,i,7) for i in range(6)})==6
assert len({pow(17,i,23) for i in range(22)})==22
rows = []
for n in range(1,20):
    powers = [6*j for j in range(11) if n*pow(17,6*j,23)%23==1]
    if powers:
        rows.append((n,powers[0]))
print("rows and Frobenius powers", rows)
M = lcm(*range(1,161))

def entry(n,j):
    # a=zeta, b=1, y=zeta^j, exponents are mod 7.
    z = [0]*7
    for u in range(1,7):
        weight = M//(23*u) + M//(161+n-23*u)
        z[(j*(n-23*u)+23*u)%7] += weight
        z[j*(n-23*u)%7] -= weight
    return z

def multiply(x,y):
    return [sum(x[j]*y[i-j] for j in range(7)) for i in range(7)]

def minor(ns):
    mat = [[entry(n,j) for j in range(2,7)] for n in ns]
    out = [0]*7
    for perm in permutations(range(5)):
        sign = (-1)**sum(perm[i]>perm[j] for i in range(5) for j in range(i+1,5))
        v = [sign]+[0]*6
        for i,j in enumerate(perm):
            v = multiply(v,mat[i][j])
        out = [a+b for a,b in zip(out,v)]
    return [x-out[-1] for x in out[:-1]]

ns = [n for n,_ in rows[:5]]
coeffs = minor(ns)
content = gcd(*coeffs)
assert content>0
original = content
for j in range(2,161):
    while content%j==0:
        content //= j
print("minor",ns,"common factor after removing primes <=160",content)
print("primitive coefficients",*[a//original for a in coeffs])

ns2 = [n for n,_ in rows[1:6]]
more = minor(ns2)
joint = gcd(*more,content)
print("second minor",ns2,"remaining common divisor", joint)
assert joint==163*167
assert all(joint%j for j in range(17, joint+1, 161))
print("no remaining divisor congruent to 17 mod 161")
