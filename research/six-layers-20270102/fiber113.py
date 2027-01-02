"""A complete parameter table for the compressed (11,7) edge over F_29.
The normalized coefficient of t is one. No external algebra package is used.
"""
from hashlib import sha256
from pathlib import Path
from functools import lru_cache

P=29
def trim(a):
    a=list(a)
    while a and a[-1]==0:a.pop()
    return a

def plus(a,b,sign=1):
    v=a+[0]*max(0,len(b)-len(a))
    for j,x in enumerate(b):v[j]=(v[j]+sign*x)%P
    return trim(v)

def conv(a,b):
    if not a or not b:return []
    q=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                q[i+j]+=x*y
    return trim(c%P for c in q)

def divrem(a,b):
    assert b
    w=list(a)
    q=[0]*max(0,len(a)-len(b)+1)
    inv=pow(b[-1],-1,P)
    for i in range(len(q)-1,-1,-1):
        c=w[i+len(b)-1]*inv%P
        q[i]=c
        for j,t in enumerate(b):w[i+j]=(w[i+j]-c*t)%P
    assert not any(w[len(b)-1:])
    return trim(q),trim(w)

def egcd(a,b):
    x,y=[1],[]
    while b:
        q,r=divrem(a,b)
        a,b=b,r
        x,y=y,plus(x,conv(q,y),-1)
    assert a
    inv=[pow(a[-1],-1,P)]
    return conv(inv,a),conv(inv,x)

def read():
    s=Path(__file__).with_name("points99.tsv").read_text(encoding="ascii")
    assert len(s.splitlines())==5
    rows=[]
    for name,line in zip(["H","g2","g3","g4","g5"],s.splitlines()):
        key,v=line.split("\t")
        assert key==name
        data=list(map(int,v.split()))
        assert all(0<=c<P for c in data) and data[-1]!=0
        rows.append(data)
    assert len(rows[0])==100 and rows[0][-1]==1 and rows[1]==[0,1]
    assert all(len(u)<=99 for u in rows[1:])
    return s,rows

def ordinary_edge(rows):
    H,*R=rows
    md=lambda x:divrem(x,H)[1]
    add=lambda *terms:trim([sum(c*f[j] for c,f in terms if j<len(f))%P
                            for j in range(max((len(f) for c,f in terms),default=0))])
    mul=lambda x,y:md(conv(x,y))
    g=[[1],[1]]+R
    # Solve f^2*g=1 successively, independently of the generator.
    f=[[1]]
    for i in range(1,13):
        a=add(*[(1,mul(mul(f[j],f[k]),g[i-j-k])) for j in range(i)
                for k in range(i) if 0<=i-j-k<=5])
        f.append(conv([(-pow(2,-1,P))%P],a))
    assert all(not x for x in f[9:])
    f=f[:9]
    assert egcd(f[8],H)[0]==egcd(g[5],H)[0]==[1]
    # Check the edge differential in reversed coefficient order.
    for d in range(14):
        c=add(*[(7*(d-j)-11*j,mul(f[d-j],g[j]))
                for j in range(6) if 0<=d-j<=8])
        assert c==(mul(f[8],g[5]) if d==13 else [])
    return f,g

def cycles(H):
    # In a square-free polynomial, gcd(T^(p^j)-T,H) counts
    # the roots of degrees dividing j. No factorization is required.
    derivative=trim(i*c%P for i,c in enumerate(H) if i)
    assert egcd(derivative,H)[0]==[1]
    x=[0,1]
    a=x
    def modmul(x,y):return divrem(conv(x,y),H)[1]
    counts={}
    for j in range(1,100):
        t=a
        for b in bin(P)[3:]:
            t=modmul(t,t)
            if b=="1":t=modmul(t,a)
        a=t
        r=len(egcd(H,plus(a,x,-1))[0])-1
        r-=sum(d*k for d,k in counts.items() if j%d==0)
        assert r>=0 and r%j==0
        if r:counts[j]=r//j
        if sum(d*k for d,k in counts.items())==99:break
    assert counts=={1:1,5:1,8:1,33:1,52:1}
    return counts

@lru_cache(None)
def mons(d,j=5):
    if d<0:return ()
    if j==1:return (0,) if d==0 else ()
    return mons(d,j-1)+tuple(x+(64**(j-1)) for x in mons(d-j,j))

def leading():
    # Leading weighted forms at g_1=0 of the 4 gaps in g_2,...,g_5.
    p=29
    assert all((7*i-11*j)%p for i in range(9) for j in range(6) if i+j)
    assert (2*11+7)%p==0
    c=11*pow(7,-1,p)%p
    seq=[{0:1}]
    for i in range(1,13):
        row={}
        for j in range(2,min(i,5)+1):
            for a,x in seq[i-j].items():
                b=a+64**(j-1)
                row[b]=(row.get(b,0)+x*((c+1)*j-i)*pow(i,-1,p))%p
        seq.append({a:x for a,x in row.items() if x})
        assert set(seq[i]).issubset(mons(i))
    # Coefficientwise check (sum seq)^2 * g = 1 through t^12.
    from collections import defaultdict
    for d in range(13):
        q=defaultdict(int)
        for i in range(min(d,5)+1):
            if i==1:continue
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
    for d in range(34):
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
    assert sum(counts)==99 and counts[29:]==[0]*5
    print("g1=0 homogeneous quotient counts",*counts)
    print("full ranks 29 to 33",*[len(mons(i)) for i in range(29,34)])

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    weighted_ranks()
    s,rows=read()
    print("points99.tsv",sha256(s.encode()).hexdigest())
    print("polynomial degrees",*[len(x)-1 for x in rows])
    print("Frobenius cycles",cycles(rows[0]))
    f,g=ordinary_edge(rows)
    print("coefficients at T=0",*[x[0] if x else 0 for x in f],
          "/",*[x[0] if x else 0 for x in g])
    print("PASS - 99 distinct normalized edge pairs and both top coefficients invertible")
