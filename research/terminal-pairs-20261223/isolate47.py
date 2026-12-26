"""Auxiliary-prime bound and the surviving coefficient of the second variation."""
from fractions import Fraction as F
from sympy import primerange, isprime

if not __debug__:
    raise RuntimeError("Enable assertions")


def logbounds(x):
    # Integrate twice the geometric series between 0 and (x-1)/(x+1).
    t = F(x-1,x+1)
    N = 512
    v = 2*sum(t**(2*k+1)/(2*k+1) for k in range(N))
    return v, v+2*t**(2*N+1)/((2*N+1)*(1-t*t))


L, M, U = F(434,100), F(553,100), F(485,100)
assert logbounds(77)[0]>L and logbounds(254)[0]>M
assert logbounds(127)[1]<U
bound = F(5,2)*(1+U/L)/M + F(2,127) + U/(127*L)
assert bound<1
print("large-P upper bound",bound)


def witness(g,P,primes):
    for v in range(1,P):
        t = 1+g*v
        if t%P==0:
            continue
        for u in primes:
            while t%u==0:
                t//=u
        if t>1:
            return v
    raise AssertionError((g,P))


total = 0
for P in primerange(7,127):
    primes = list(primerange(2,2*P-1))
    k = len(primes)-1
    assert k<P-2
    count = 0
    g = 77
    while g**(P-2-k)<(P-1)*P**k:
        if g%P:
            witness(g,P,primes)
            count+=1
        g+=1
    if count:
        print("P, k, cutoff, count",P,k,g,count)
    total += count
print("finite cases",total)


def order(j,P):
    v = 0
    while j%P==0:
        j//=P
        v+=1
    return v


def pole(p,q,P):
    assert len(set((p,q,P)))==3 and all(isprime(u) for u in (p,q,P))
    g,D = p*q,p*q*P
    # j == 0 mod p, j == 1 mod q, and the opposite conditions for k.
    J = range(p*pow(p,-1,q),D,g)
    K = range(q*pow(q,-1,p),D,g)
    j0, = [j for j in J if j%P==0]
    k0, = [k for k in K if k%P==0]
    A,B = order(j0,P), order(k0,P)
    terms = []
    for j in J:
        for k in K:
            i = (1-j-k)%D
            if not i:
                continue
            assert i%g==0 and i%P!=0
            for r,t in ((i,j),(j,k),(i,k)):
                u = P**(A+B)*(1+r+t+D*(r+t>D))
                v = r*t
                while v%P==0:
                    assert u%P==0
                    v//=P
                    u//=P
                a = u*pow(v,-1,P)%P
                if a:
                    terms.append((i,r,t,a))
    assert terms==[((1-j0-k0)%D,j0,k0,pow((j0//P**A)*(k0//P**B),-1,P))]
    print("p,q,P; orders; surviving term",p,q,P,A,B,terms[0])


for triple in ((7,11,13),(11,13,7),(23,41,7),(13,19,11),(7,11,79)):
    pole(*triple)
