"""Find and verify a rational open cover for (1858). No floating point."""
from bisect import bisect_right
from math import gcd, isqrt
from functools import lru_cache

BOUND = 1_000_000

def prime_table(u):
    a = bytearray(b"\x01")*(u+1)
    a[:2] = b"\0\0"
    for i in range(2, isqrt(u)+1):
        if a[i]:
            a[i*i::i] = b"\0"*((u-i*i)//i+1)
    return a

@lru_cache(maxsize=None)
def smooth(n):
    assert n>=1
    for p in (2,3,5):
        while n%p == 0:
            n //= p
    return n == 1

def direct(primes):
    checked = 0
    for h in range(7,100):
        if gcd(h,30)!=1:
            continue
        cap = max(26,h)
        for Q in range(7,h+1):
            if h%Q or Q not in primes:
                continue
            for b in range(1,h+1):
                if h%b:
                    continue
                for d in range(2*b+1, cap*b+1):
                    if gcd(b,d)!=1:
                        continue
                    # d/b <= cap; the upper bound P < h*d/b is below 10000.
                    for p in primes:
                        if p<=h or p*b<=d or d%p==0:
                            continue
                        if p*b>=h*d:
                            break
                        v,n = divmod(p*b,d)
                        if n>0 and 2*n<d+2*b and v%Q:
                            checked += 1
                            break
                    if not (p>h and d%p and d<p*b<h*d and
                            (p*b//d)%Q and 0<2*(p*b%d)<d+2*b):
                        raise ArithmeticError((h,Q,b,d,p))
    return checked

def choose(a,b,primes):
    # At X=a/b, look for two disjoint pairs with 2,3,5-smooth gcd of labels.
    for margin in (True,False):
        spare = []
        used = []
        for p in primes:
            v,r = divmod(p*b,a)
            if not r or 2*r>=a+2*b or (margin and 6*r<a):
                continue
            for i,(_,w) in enumerate(spare):
                if smooth(gcd(v,w)):
                    used.append((p,v))
                    used.append(spare.pop(i))
                    if len(used)==4:
                        return used
                    break
            else:
                spare.append((p,v))
    raise ArithmeticError((a,b,primes[0],primes[-1]))

def validate(H,K,a,b,row,table):
    # Separate check in the original strict inequalities, independent of margin.
    assert len({p for p,_ in row})==4
    for j in (0,2):
        z = gcd(row[j][1],row[j+1][1])
        while z!=1:
            e = gcd(z,30)
            assert e>1
            z //= e
    right,den = row[0]
    for p,v in row:
        assert K<p<2*H and table[p] and v>0
        assert 2*(p-1)*b < (2*v+1)*a and v*a<p*b
        if p*den < right*v:
            right,den = p,v
    assert right*b>den*a
    return right,den

def cover(bound=BOUND):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    table = prime_table(max(10000, 2*bound))
    primes = [i for i,a in enumerate(table) if a]
    print("small-h direct witnesses:",direct(primes),flush=True)
    H = 100
    total = 0
    while H<=bound:
        K = 6*H//5
        pool = primes[bisect_right(primes,K):bisect_right(primes,2*H-1)]
        a,b,count = 2,1,0
        while a<=K*b:
            row = choose(a,b,pool)
            a,b = validate(H,K,a,b,row,table)
            count += 1
        print(H,K,count,a,b,flush=True)
        total += count
        H = K+1
    print("continuous certificate blocks through",H-1,"intervals",total)

if __name__=="__main__":
    cover()
