"""G620--622. Exact ideal checks in characteristic three, with bit-set elimination."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations_with_replacement
import sympy as F

z=F.Symbol("z")
def cube(X):
    return sum(c**3*z**(3*u[0]) for u,c in F.Poly(X,z).terms())

def tasks(l,odd=False):
    for d in range(l+1):
        for i in range(d+1):
            for j in ((2,) if odd else (1,2)):
                if min(d-i-(2-j),l+d+1-4*i,2*l+1-4*(d-i)-j)<0:
                    continue
                yield (l,d,i,j)

def equations(l,d,i,j,mode="full"):
    k=l-d
    m=2*l+1
    r=l+d+1-4*i
    s=m-4*(d-i)
    assert i>=0 and d-i>=2-j and r>=0 and s>=j
    vs=[]
    weights=[]
    def monic(c,n,b=0):
        x=F.symbols(c+"0:"+str(n-b))
        weights.extend(range(n-b,0,-1))
        vs.extend(x)
        return z**n+sum(t*z**u for u,t in enumerate(x,b))
    T=monic('t',k)
    A=monic('a',i)
    B=monic('b',d-i,2-j)
    X=T*A*cube(A)
    Y=B*cube(B)
    if mode=="S":
        R=monic('r',r)
        S,rem=F.div(1+X*R,Y,z)
        S=F.Poly(S,z)
        e=[S.nth(u) for u in range(j)]+F.Poly(rem,z).all_coeffs()
        S=S.as_expr()
    elif mode=="R":
        S=monic('s',s,j)
        R,rem=F.div(Y*S-1,X,z)
        e=F.Poly(rem,z).all_coeffs()
    else:
        assert mode=="full"
        R=monic('r',r)
        S=monic('s',s,j)
        f=F.Poly(Y*S-X*R-1,z)
        e=[f.nth(u) for u in range(m)]
    g=F.Poly(R*S-z*z*cube(T),z)
    e+=[g.nth(u) for u in range(1,3*k+2) if u%3!=1]
    # The leading terms in the two relations have already cancelled.
    assert F.degree(Y*S-X*R-1,z)<m and g.degree()<3*k+2
    e=[h for h in e if h!=0]
    return e,vs,weights

def plus(u,v):
    return tuple(x+y for x,y in zip(u,v))

def unit(case,mode,cap,limit=27000,verbose=False):
    l,d,i,j=case
    eqs,v,ws=equations(*case,mode)
    m=2*l+1
    def wt(ex):
        return sum(x*y for x,y in zip(ws,ex))%m
    gens=[]
    for idx,f in enumerate(eqs):
        p=F.Poly(f,*v,modulus=3)
        if p.is_zero:
            continue
        ts=[(a,int(b)) for a,b in p.terms()]
        w=wt(ts[0][0])
        assert all(wt(a)==w for a,b in ts)
        gens.append((int(p.total_degree()),(-w)%m,ts,idx))
    n=len(v)
    zero=(0,)*n
    mons=defaultdict(list)
    cols={}
    piv={}
    hist={}
    tried=0
    for D in range(cap+1):
        for I in combinations_with_replacement(range(n),D):
            ex=tuple(I.count(i) for i in range(n))
            w=wt(ex)
            if w==0:
                cols[ex]=len(cols)
                if len(cols)>limit:
                    return None
            if D<cap:
                mons[D,w].append(ex)
        for deg,r,ts,idx in gens:
            for ex in mons[D-deg,r]:
                a=b=p=q=0
                for u,sgn in ts:
                    bit=1<<cols[plus(u,ex)]
                    if sgn==1:
                        a|=bit
                    else:
                        b|=bit
                tried+=1
                while a|b:
                    k=max(a.bit_length(),b.bit_length())-1
                    if k not in piv:
                        pos=bool(a>>k)
                        piv[k]=(a,b) if pos else (b,a)
                        hist[k]=(idx,ex,1 if pos else -1,p,q)
                        break
                    c,e=piv[k]
                    if a>>k:
                        c,e=e,c
                        q|=1<<k
                    else:
                        p|=1<<k
                    f=~(a|b)
                    g=~(c|e)
                    a,b=(f&c)|(g&a)|(b&e),(f&e)|(g&b)|(a&c)
                if 0 in piv:
                    assert piv[0]==(1,0) and cols[zero]==0
                    mul=defaultdict(int,{0:1})
                    cert=[]
                    for k in sorted(hist):
                        h=mul[k]%3
                        if h==0:
                            continue
                        t,ee,sign,p,q=hist[k]
                        h=(h*sign)%3
                        cert.append((t,ee,h))
                        for mask,sgn in ((p,1),(q,-1)):
                            while mask:
                                low=mask&-mask
                                c=low.bit_length()-1
                                assert c>k
                                mul[c]+=sgn*h
                                mask^=low
                    # Independent verification, no pivot data nor bit arithmetic.
                    checked=defaultdict(int)
                    terms=[F.Poly(f,*v,domain=F.ZZ).terms() for f in eqs]
                    for ix,ee,h in cert:
                        for power,coeff in terms[ix]:
                            mon=tuple(power[t]+ee[t] for t in range(n))
                            checked[mon]+=int(coeff)*h
                    assert {k:c%3 for k,c in checked.items() if c%3}=={zero:1}
                    digest=sha256(repr(cert).encode("ascii")).hexdigest()
                    return D,len(cols),tried,len(cert),digest
        if verbose:
            print("progress",case,mode,D,len(cols),len(piv),flush=True)
    return None

def examples():
    """Verify the Frobenius family in F9[z] by reducing a^2+1."""
    a=F.symbols("a")
    for h in (1,2):
        M=3**(2*h)
        def reduce(f):
            f=F.Poly(f,a,z,modulus=3)
            d={}
            for (i,j),v in f.terms():
                t=(i%2,j)
                d[t]=(d.get(t,0)+int(v)*(-1)**(i//2))%3
            return F.Poly.from_dict(d,(a,z),modulus=3).as_expr()
        def mul(*args):
            p=1
            for f in args:
                p=reduce(p*f)
            return p
        def power(f,n):
            p=1
            while n:
                if n%2:
                    p=mul(p,f)
                n//=2
                if n:
                    f=mul(f,f)
            return p
        H=mul(a*z,a*z-1)
        t=power(H,(M-1)//4)
        v=mul(-a,t)
        q=power(a*z-1,M)
        p=mul(-a,q)
        A=reduce(z*power(v,3)+z**2*power(t,3))
        P=reduce(power(p,3)+z*power(q,3))
        assert reduce(p*t-q*v)==0 and v.subs(z,0)==0
        assert reduce(q*(q+1)+t*A)==0
        assert reduce(z*P*(F.diff(P,z)+1)+power(A,4))==0
        assert F.degree(t,z)==(M-1)//2
        assert F.degree(A,z)==(3*M+1)//2 and F.degree(P,z)==3*M+1
        assert reduce(P.subs(z,0)+a)==0 and reduce(F.diff(P,z).subs(z,0)+1)==0
        print("F9 family",M,"degree t",(M-1)//2,"degree A",(3*M+1)//2)

if __name__=="__main__":
    tests=list(tasks(3))
    assert len(tests)==6
    for case in tests:
        mode="S" if case[1]==0 else "R"
        r=unit(case,mode,11)
        assert r
        print("unit",case,mode,*r)
    examples()
