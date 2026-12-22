"""Sparse elimination over Z[m]. Check every division used to normalize a row.
The pivot search simply picks one valid polynomial combination at a time.
"""
from ends36 import forms,report
from flint import fmpz_poly
from functools import lru_cache

@lru_cache(None)
def mons(d,n=6):
    if d<0:return []
    if n==1:return [(d,)]
    return [(i,)+t for i in range(d+1) for t in mons(d-i,n-1)]

def split(t):
    f={}
    for (j,*e),v in t.to_dict().items():f.setdefault(tuple(map(int,e)),fmpz_poly())[int(j)]=v
    return f
def parity(u):return (u[1]+u[5])%2
def raw(F,d,p=1):
    C=[z for z in mons(d) if parity(z)==p]
    C.sort(key=lambda z:(-(z[1]+z[5]),-z[1],z))
    H={e:i for i,e in enumerate(C)}
    T=[]
    for v in F:
        f=split(v.n)
        e=next(iter(f))
        for s in mons(d-sum(e)):
            if parity(e)^parity(s)!=p:continue
            T.append({H[tuple(a+b for a,b in zip(g,s))]:x for g,x in f.items()})
    return C,T

def roots_above_one(t):
    """Fujiwara-type bound, modular filters, then exact integer evaluation."""
    n=len(t)-1
    assert n>0 and t[-1]
    e=max([1]+[1+(a.bit_length()-t[-1].bit_length()+n-i)//(n-i)
                   for i,a in enumerate(t[:-1]) if a])
    B=1<<e
    assert all(abs(a) << (n-i) <= abs(t[-1]) << (e*(n-i))
               for i,a in enumerate(t[:-1]) if a)
    sol=[0]
    M=1
    mod=2
    # The test only uses congruences. A composite, coprime modulus is fine.
    from math import gcd
    while M<B and sol:
        mod+=1
        if gcd(M,mod)>1:continue
        co=[a%mod for a in t[::-1]]
        rr=[]
        for u in range(mod):
            x=0
            for a in co:x=(x*u+a)%mod
            if not x:rr.append(u)
        h=pow(M,-1,mod)
        sol=[v+M*((u-v)*h%mod) for v in sol for u in rr if v+M*((u-v)*h%mod)<B]
        M*=mod
    g=fmpz_poly(list(t))
    return B,[i for i in sol if i>=2 and not g(i)]

def check_denominators(divs):
    largest=1
    roots=set()
    for t in sorted(divs,key=lambda v:(len(v),v)):
        B,r=roots_above_one(t)
        largest=max(largest,B)
        roots.update(r)
    print("largest upper bound",largest)
    print("exceptional integers",sorted(roots))
    assert not roots
    # Optional independent check with FLINT's integer-root algorithm.
    import sys
    if '--roots' in sys.argv:
        assert not {int(a) for t in divs for a,u in fmpz_poly(list(t)).roots() if a>=2}

def primitive(T,divs):
    if not T:return T
    g=next(iter(T.values()))
    for f in T.values():
        g=g.gcd(f)
        if g==1:return T
    if g.degree()>0:divs.add(tuple(map(int,g.coeffs())))
    V={j:f//g for j,f in T.items()}
    assert all(f*g==T[j] for j,f in V.items())
    return V

def cancel_row(T,P,j,divs):
    if j not in T:return T
    h=T[j]
    g=P[j]
    d=h.gcd(g)
    g,h=g//d,h//d
    assert h*P[j]==g*T[j]
    A={a:f*g for a,f in T.items() if a!=j}
    for a,f in P.items():
        if a==j:continue
        v=A.get(a,0)-f*h
        if v:A[a]=v
        elif a in A:del A[a]
    return primitive(A,divs)

def solve(C,T):
    divs=set()
    b=C.index((0,5,0,1,0,0))
    T=[primitive(t,divs) for t in T]
    steps=[]
    while T:
        H=[t for t in T if len(t)==1 and b in t]
        if H:
            assert H[0][b] in (1,-1)
            print("isolated",C[b],"after",len(steps),"pivots",flush=True)
            break
        freq=[0]*len(C)
        for t in T:
            for a in t:freq[a]+=1
        rating,i,j=min(((len(t)+2)*(f.degree()+2)*(2+freq[j]),i,j)
                        for i,t in enumerate(T) for j,f in t.items() if j!=b)
        P=T.pop(i)
        steps.append((i,j))
        T=[cancel_row(t,P,j,divs) for t in T]
        T=[t for t in T if t]
        if len(steps)%20==0:
            print("pivot",len(steps),len(T),len(P),P[j].degree(),"cost",rating,"max degree",
              max((f.degree() for t in T for f in t.values()),default=0),"divisors",len(divs),flush=True)
    else:raise ValueError("missing unit")
    print("nonconstant divisors",len(divs),"sum of degrees",sum(len(t)-1 for t in divs),flush=True)
    check_denominators(divs)

if __name__=="__main__":
    if not __debug__:raise SystemExit("enable assertions")
    F=forms()
    report(F)
    C,T=raw(F,6)
    print("rows,columns",len(T),len(C),flush=True)
    assert (len(T),len(C))==(248,216)
    solve(C,T)
