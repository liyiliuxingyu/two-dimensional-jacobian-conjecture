"""Count equal-weight reductions and bound the dehomogenized (11,7) edge algebra."""
from functools import lru_cache
from itertools import combinations
from math import comb,isqrt

def isprime(n):
    return n>1 and all(n%i for i in range(2,isqrt(n)+1))

def no_subsum(m,b,v,u,p):
    return all((v*i-u*j)%p for i in range(m+1) for j in range(b+1) if i+j)

def necklaces(k,a,p):
    m,b=3*k-1,3*k-4
    u,v=k+a*m,k-1+a*b
    N=m+b
    assert isprime(p) and (p-1)%N==0 and p>N
    assert u*v%p and (u+v)%p==0
    assert v*m-u*b==1 and N*u%p==p-1
    assert no_subsum(m,b,v,u,p)
    z=next(i for i in range(2,p) if pow(i,N,p)==1 and
           all(pow(i,j,p)!=1 for j in range(1,N)))
    roots=[pow(z,i,p) for i in range(N)]
    assert all(sum(pow(q,j,p) for q in roots)%p==0 for j in range(1,N))
    count=checked=0
    seen=set()
    for B in combinations(range(N),b):
        if B in seen:continue
        orbit={tuple(sorted((i+j)%N for i in B)) for j in range(N)}
        assert len(orbit)==N and not seen.intersection(orbit)
        seen.update(orbit)
        count+=1
        # Verify every representative using the top differential, not just cardinality.
        def factor(indices):
            f=[1]
            for i in indices:
                g=[0]*(len(f)+1)
                for j,c in enumerate(f):
                    g[j]=(g[j]-roots[i]*c)%p
                    g[j+1]=(g[j+1]+c)%p
                f=g
            return f
        F=factor(j for j in range(N) if j not in B)
        G=factor(B)
        eq=[0]*(N+1)
        for i,x in enumerate(F):
            for j,y in enumerate(G):
                eq[i+j]+=(1+u*j-v*i)*x*y
        assert eq[0]%p and all(t%p==0 for t in eq[1:])
        checked+=1
    assert len(seen)==comb(N,b)==N*count
    print("equal weights",k,a,u,v,p,"primitive",z,"orbits",count,"checked",checked)

@lru_cache(None)
def mons(d,j=4):
    if d<0:return ()
    if j==0:return (0,) if d==0 else ()
    return mons(d,j-1)+tuple(x+(64**(j-1)) for x in mons(d-j,j))

def leading():
    # Leading weighted forms at g_5=0 of the 4 gap equations in g_1,...,g_4.
    p=29
    assert no_subsum(8,5,7,11,p) and isprime(p)
    assert (2*11+7)%p==0
    c=11*pow(7,-1,p)%p
    seq=[{0:1}]
    for i in range(1,13):
        row={}
        for j in range(1,min(i,4)+1):
            for a,x in seq[i-j].items():
                b=a+64**(j-1)
                row[b]=(row.get(b,0)+x*((c+1)*j-i)*pow(i,-1,p))%p
        seq.append({a:x for a,x in row.items() if x})
        assert set(seq[i]).issubset(mons(i))
    # Coefficientwise check (sum seq)^2 * g = 1 through t^12.
    from collections import defaultdict
    for d in range(13):
        q=defaultdict(int)
        for i in range(min(d,4)+1):
            z=0 if i==0 else 64**(i-1)
            for j in range(d-i+1):
                for x,a in seq[j].items():
                    for y,b in seq[d-i-j].items():
                        q[x+y+z]+=a*b
        assert {a:x%p for a,x in q.items() if x%p}==({0:1} if d==0 else {})
    return seq[9:]

def weighted_ranks():
    p=29
    generators=leading()
    counts=[]
    for d in range(37):
        pivots={}
        for j,poly in enumerate(generators,9):
            for h in mons(d-j):
                row={m+h:a for m,a in poly.items()}
                while row:
                    t=min(row)
                    if t not in pivots:
                        inv=pow(row[t],-1,p)
                        pivots[t]={m:a*inv%p for m,a in row.items()}
                        break
                    z=row[t]
                    for m,a in pivots[t].items():
                        c=(row.get(m,0)-z*a)%p
                        if c:row[m]=c
                        else:row.pop(m,None)
        assert set(pivots).issubset(mons(d))
        counts.append(len(mons(d))-len(pivots))
    assert counts[33:]==[0]*4
    assert counts[:33]==counts[32::-1]
    assert sum(counts)==495
    print("quotient counts",*counts)
    print("weight 33..36 full ranks",*[len(mons(i)) for i in range(33,37)])
    print("bound",sum(counts),"unscaled",sum(counts)//5)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    for k in range(3,8):
        m,b=3*k-1,3*k-4
        u,v=k+m,k-1+b
        p=next(p for p in range(m+b+1,5000) if isprime(p) and no_subsum(m,b,v,u,p))
        print("positive parameter one",k,u,v,comb(m+b,m)//(m+b),"first prime",p)
    necklaces(3,20,53)
    necklaces(4,70,191)
    weighted_ranks()
    print("PASS - two equal-weight fibers and four weighted rank bounds")
