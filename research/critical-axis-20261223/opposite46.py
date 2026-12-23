"""Independent h-first enumeration for G1823: no calls to the height sieve."""
from array import array
from bisect import bisect_right
from hashlib import sha256
from math import isqrt
from pathlib import Path

LIMIT = 1_000_000

def spf(n):
    # Each entry is the least prime factor of the index, for indices >= 2.
    a = array("I", range(n+1))
    for i in range(2, isqrt(n)+1):
        if a[i] == i:
            for j in range(i*i, n+1, i):
                if a[j] == j:
                    a[j] = i
    return a

def factors(n):
    while n>1:
        p = first[n]
        n //= p
        a = p
        while n%p==0:
            n //= p
            a *= p
        yield p, a

def sqrt_two(p):
    # Use x^((p+1)/2) in F_p[x]/(x^2-2*a*x+2);
    # its value is a root of 2 if the latter polynomial is irreducible.
    a = 0
    while pow((a*a-2)%p, (p-1)//2, p) != p-1:
        a += 1
    d = (a*a-2)%p
    u, v = 1, 0
    x, y = a, 1
    j = (p+1)//2
    while j:
        if j & 1:
            u, v = (u*x+v*y*d)%p, (u*y+v*x)%p
        x, y = (x*x+y*y*d)%p, (2*x*y)%p
        j //= 2
    assert v==0 and u*u%p==2
    return u

def roots(h):
    # Chinese remaindering of the two simple roots mod each prime power.
    if h==1:
        return (0,)
    z = [0]
    mod = 1
    for p, power in factors(h):
        if p%8 not in (1,7):
            return ()
        if p not in cache:
            cache[p] = sqrt_two(p)*pow(2,-1,p)%p
        a = cache[p]
        e = p
        while e < power:
            e *= p
            a = (a-(2*a*a-1)*pow(4*a,-1,e))%e
        j = pow(mod, -1, power)
        z = [v+mod*((w-v)*j%power) for v in z for w in (a,-a)]
        mod *= power
    assert mod==h and len(set(z))==len(z)
    return z

def candidates(bound):
    result = []
    for h in range(1, bound):
        for z in roots(h):
            c = h+1+z
            if not 6 <= c <= bound:
                continue
            D, k = 2*(c-1)**2-1, 2*c-1
            g, rem = divmod(D,h)
            assert rem==0
            if k<g<2*k:
                result.append((c,g,h))
    return sorted(result)

def nu_list(g,h):
    dv = [1]
    for n in (g,h):
        for p,a in factors(n):
            b = 1
            old = dv[:]
            while b<a:
                b *= p
                dv.extend(x*b for x in old)
    return sorted(set(dv))

def witness(h, g, k, Q, nu):
    D = g*h
    lower = max(h, g//nu)
    product = 1
    chosen = []
    j = bisect_right(primes, lower)
    while j<len(primes) and nu*primes[j]<D:
        p = primes[j]
        u,r = divmod(nu*p,g)
        if D%p and 1<=r<=k and u%Q:
            assert first[p]==p and p>h and p*nu<D
            chosen.append(p)
            product *= p
            if product>2*k-g:
                assert len(chosen)<=2 and len(set(chosen))==len(chosen)
                return tuple(chosen)
        # Skip only the suffix of a row with forbidden quotient or remainder.
        if r>k or u%Q==0:
            j = bisect_right(primes, ((u+1)*g)//nu, lo=j+1)
        else:
            j += 1
    raise ValueError((h,g,k,Q,nu))

def check(bound):
    pairs = candidates(bound)
    assert len(set(pairs))==len(pairs)
    digest = sha256()
    count = 0
    for c,g,h in pairs:
        k = 2*c-1
        R = 2*k-g
        dv = [d for d in nu_list(g,h) if d<=R//2 or d==R]
        for Q,_ in factors(h):
            for nu in dv:
                row = (c,g,Q,nu,*witness(h,g,k,Q,nu))
                digest.update((" ".join(map(str,row))+"\n").encode("ascii"))
                count += 1
    print("h-first sieve, range 6..",bound)
    print("heights",len(set(c for c,_,_ in pairs)),"polygons",len(pairs),"tests",count)
    print("ordered witnesses sha256",digest.hexdigest())
    expected = Path(__file__).with_name("separate.log").read_text(encoding="utf8")
    assert expected.split()[-1] == digest.hexdigest()
    print("Independent certificate streams have matching digests.")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    first = spf(8*LIMIT+100)
    primes = [i for i in range(2,len(first)) if first[i]==i]
    cache = {}
    check(LIMIT)
