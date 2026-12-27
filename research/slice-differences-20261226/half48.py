"""Check the two residue obstructions on the bounded set of prime pairs."""
from math import isqrt
from collections import Counter
from hashlib import sha256

if not __debug__:
    raise RuntimeError("Enable assertions")


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def check(p,q):
    h,M = p*q,q*q
    s = (h+1)//2
    count = Counter()
    # e is the least positive representative of -1/P modulo q^2.
    # All units e are checked, without positing the existence of P.
    for e in range(1,M):
        if e%q==0:
            continue
        if e>=h and (e>=2*h or e%p):
            count["first"]+=1
            continue
        a = pow(e,-1,M)
        if a<p and (p+1)*a<=s:
            count["two"]+=1
            continue
        for n in range(2,s+1):
            u = n*e%M
            if u>=h and (u>=2*h or u%p) and n%p and n%q:
                count["later"]+=1
                break
        else:
            raise AssertionError((p,q,e))
    assert sum(count.values())==q*(q-1)
    return count


total = Counter()
pairs = 0
trace = sha256()
for p in filter(prime,range(7,79)):
    rows = Counter()
    size = 0
    for q in filter(prime,range(p+1,8*p)):
        c = check(p,q)
        trace.update(f"{p} {q} {c['first']} {c['two']} {c['later']}\n".encode())
        rows.update(c)
        size+=1
    print(p,size,rows["first"],rows["two"],rows["later"])
    pairs+=size
    total.update(rows)
print("pairs and all units",pairs,sum(total.values()))
print("first, two, later",total["first"],total["two"],total["later"])
print("checksum",trace.hexdigest())
