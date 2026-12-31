"""Direct local return on roots, then finite polynomial fibres."""
from itertools import combinations_with_replacement
from math import gcd, isqrt
from collections import Counter
from functools import lru_cache

@lru_cache(None)
def factors(L):
    return [p for p in range(2,L+1) if L%p==0 and all(p%i for i in range(2,isqrt(p)+1))]

def lifts():
    # t returns iff the winding is a multiple of its signed order.
    count = Counter()
    for e in range(2,16):
        for n in range(1,13):
            if gcd(e,n) != 1:
                continue
            for z in range(1,10):
                for f in range(1,8):
                    if gcd(f,n*z)>1:
                        continue
                    for u in range(0,15):
                        q, rem = divmod(e-n*u, f)
                        if rem or q==0:
                            continue
                        # f*a0 = u mod e*z is also required at t=0.
                        g = gcd(f,e*z)
                        if u % g:
                            continue
                        base = ((u//g)*pow(f//g,-1,e*z//g))%(e*z//g)
                        for aa in range(base,e*z,e*z//g):
                            if (n*aa+q)%e:
                                count["rejected missing congruence"]+=1
                                continue
                            def closes(k,l):
                                d,r = divmod(e*l+n*k,q)
                                return r == 0 and (aa*d+k)%(e*z)==0
                            assert closes(-u,1)
                            # Minimality by checking a prime-index divisor.
                            L = z*abs(q)
                            assert closes(L,0)
                            assert all(not closes(L//p,0) for p in factors(L))
                            assert L//gcd(L,e-n*u)==z
                            count["zero" if q>0 else "pole"] += 1
    print("local lifts",sorted(count.items()))

def partitions(F,m):
    # A partition is a ramified finite fibre. All unlisted fibres are unramified.
    for size in range(1,F):
        for ds in combinations_with_replacement(range(1,F-size+2),size):
            if sum(ds)!=F or any((x-ds[0])%m for x in ds):
                continue
            yield ds

def collections(F,m):
    parts = list(partitions(F,m))
    def fill(budget,lo):
        if budget==0:
            yield []
            return
        for i in range(lo,len(parts)):
            d = parts[i]
            if F-len(d) <= budget:
                for tail in fill(budget-F+len(d),i):
                    yield [d]+tail
    yield from fill(F-1,0)

def residues():
    stats=Counter()
    for m in range(1,12):
        for F in range(1,13):
            if gcd(m,F)>1:
                continue
            y=(F-1)%m+1
            for sheets in collections(F,m):
                stats["patterns"] += 1
                exc=[ds for ds in sheets if (ds[0]-1)%m]
                assert len(exc)<=1
                assert bool(exc) == (y>1)
                if exc:
                    stats["exceptional"]+=1
                    assert (len(exc[0])-1)%m==0
                    assert min(exc[0])>=y
                extras=0
                for ds in sheets:
                    c=(ds[0]-1)%m+1
                    extras+=sum((x-c)//m for x in ds)
                t=(len(exc[0])-1)//m if exc else 0
                assert (F-y)//m==extras+(y-1)*t
                assert (F==y)==(extras==0)
                if F>y:
                    stats["positive discrepancy"]+=1
                    assert max(max(ds) for ds in sheets)>m
    print("ramified fibre data",sorted(stats.items()))

# The pair of weak congruences can hold while the period check fails.
e,n,z,f,u,q,aa = 2,1,1,2,0,1,0
assert f*q==e-n*u and (f*aa-u)%(e*z)==0
assert (n*aa+q)%e and (aa*n*z+q*z)%(e*z)
print("weak data rejected:",(e,n,z,f,u,q,aa))
lifts()
residues()
