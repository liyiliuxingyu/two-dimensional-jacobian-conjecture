"""Finite proofs for G2008 at the listed triples, independent of prime asymptotics."""
from math import gcd, isqrt, lcm



def prime(n):
    return n >= 2 and all(n % a for a in range(2,isqrt(n)+1))


def powers_of_two_prime(e, k, b):
    z = k*(1 << e)+1
    assert 0<k<1<<e and k%2
    assert pow(b,(z-1)//2,z) == z-1
    # Every prime divisor of z has multiplicative group size divisible
    # by 2**e, so is strictly larger than sqrt(z).
    return z


def divisors(n):
    p=2
    while p*p<=n:
        if n%p == 0:
            yield p
            while n%p == 0:
                n//=p
        p+=1
    if n>1:
        yield n


def generation(p,P,primes,div):
    def r(T):
        return p*T*pow(1-p*T,-1,P)%P
    a=pow(r(primes[0]),-1,P)
    need=set(div)
    for T in primes[1:]:
        x=a*r(T)%P
        need={f for f in need if pow(x,(P-1)//f,P)==1}
    assert not need


def remove(p,q,P):
    h=p*q
    # G1937 discards primitive j in the period case.
    # G2010 discards them in the case with a changing mixed frequency.
    den={v:v*(1+P*(h-v)) for v in range(1,h) if gcd(1-P*v,h)>1}
    assert len(den)==p+q-1
    counts=[]
    while len(den)>1:
        gone=[]
        for v,d in den.items():
            rest=lcm(*(x for u,x in den.items() if u!=v))
            if d//gcd(d,rest)>24*h:
                gone.append(v)
        assert gone
        counts.append(len(gone))
        for v in gone:
            del den[v]
    if den:
        counts.append(1)
    return counts


def conditions(p,q,P,first,second,div):
    D=p*q*P
    for t,T in zip((p,q),first,strict=True):
        assert D<2*T<2*D and gcd(1-T,D)==t
    for T in second:
        assert p*T<D<(p+1)*T and gcd(1-p*T,D)==q
    generation(p,P,second,div)


def small(p,q,P,first,second):
    assert 7<=p<q<P and all(map(prime,(p,q,P)))
    assert all(map(prime,first+second))
    conditions(p,q,P,first,second,divisors(P-1))
    print("small",p,q,P,first,second,"elimination",remove(p,q,P))


def large(p,q,e,certs):
    h=p*q
    P,J,K,T,U=[powers_of_two_prime(e,k,b) for k,b in certs]
    assert 7<=p<q<P and prime(p) and prime(q)
    assert P>8*h*h*lcm(*range(1,h))
    conditions(p,q,P,[J,K],[T,U],divisors(2*certs[0][0]))
    print("large",p,q,e,"P =",P)


if __name__ == "__main__":
    small(7,11,3137,[120779, 120847],[30203, 30269, 30313])
    small(7,13,10007,[455393, 455339],[113843, 113921])
    small(11,13,10099,[722173, 722333],[120503, 120607, 120737])
    small(17,19,100043,[16157243, 16157069],[1795699, 1795813, 1795889])
    large(7,11,124,[(30001,3),(1155903,11),(1155781,3),(289671,5),(294291,5)])
    large(7,13,146,[(30067,3),(1368115,3),(1368783,5),(342729,5),(348267,7)])
    large(11,13,222,[(30277,3),(2166439,3),(2176239,5),(363319,3),(379543,3)])
    large(11,17,286,[(30109,3),(2815329,5),(2817427,3),(472329,5),(485419,3)])
    large(17,19,485,[(30935,3),(5014473,5),(5006633,3),(565589,3),(573569,3)])
