"""Check the last cubic elimination by a Bezout matrix. Use --full for all integers."""
import argparse
from hashlib import sha256
from pathlib import Path
import sys
from flint import fmpz_mat,fmpz_poly,fmpz
path=Path(__file__).resolve().parent.parent if __file__!="<stdin>" else Path("research")
sys.path.insert(0,str(path/"mixed-cubic-20261230"))
from long69 import obtain


def polys(p):
    d=p.to_dict()
    m,n=p.degrees()[1:3]
    return [fmpz_poly([d.get((0,i,j,0),0) for j in range(n+1)]) for i in range(m+1)]


def bez(a,b):
    m,n=len(a)-1,len(b)-1
    assert 0<m<=n and a[-1] and b[-1]
    a=a+[fmpz(0)]*(n-m)
    # Coefficients of (B(s) A(t) - A(s) B(t))/(s-t).
    # For i>=j the recurrence uses [i+1,j-1], so i must decrease.
    mat=[[0]*n for _ in range(n)]
    for i in reversed(range(n)):
        for j in range(i+1):
            t=b[i+1]*a[j]-b[j]*a[i+1]
            if j and i+1<n:
                t+=mat[j-1][i+1]
            mat[j][i]=mat[i][j]=t
    d=fmpz_mat(mat).det()
    q,r=divmod(d,b[-1]**(n-m))
    assert r==0
    return q*(-1)**(m*n+n*(n-1)//2)


def affines(p):
    """Use a separate direct binomial expansion to check the leading slot."""
    from math import comb
    for j in range(p.degree()+1):
        c=sum(p[k]*comb(k,j)*2**(k-j) for k in range(j,p.degree()+1))
        assert c>=0 and (j or c>0)


def update(d,x):
    v=int(x)
    d.update(("-" if v<0 else "+").encode("ascii"))
    d.update(format(abs(v),"x").encode("ascii")+b"\n")


def run(full):
    if not __debug__:
        raise RuntimeError("Python assertions required")
    for n in range(1,8):
        for m in range(1,n+1):
            a=[fmpz(i**3+2) for i in range(m+1)]
            b=[fmpz(i**4+1) for i in range(n+1)]
            rows=[[0]*i+p[::-1]+[0]*(k-1-i) for p,k in [(a,n),(b,m)] for i in range(k)]
            assert fmpz_mat(rows).det()==bez(a,b)
    print("Bezout signs and scaling against 28 Sylvester matrices")
    A,B=map(polys,obtain())
    assert [len(A)-1,len(B)-1]==[35,49]
    assert [max(t.degree() for t in v) for v in [A,B]]==[61,86]
    for v in [A,B]:
        affines(v[-1])
    D=49*61+35*86
    assert D==5999
    print("Leading coefficients positive for h >= 2, degree bound",D,flush=True)
    start=128
    values=[]
    digest=sha256()
    last=0
    for h in (range(2,start+D+1) if full else [2,5,93,94,128,1334,6127]):
        a,b=([c(h) for c in v] for v in [A,B])
        r=bez(a,b)
        assert r!=0
        if r<0:
            last=h
        update(digest,r)
        if h==128:
            assert r%1000000007==758198019
        if h>=start:
            values.append(r)
        if not full or h%512==0:
            print("h",h,"sign",1 if r>0 else -1,"bits",r.bit_length(),flush=True)
    print("Signed hexadecimal evaluations",digest.hexdigest(),flush=True)
    assert last==93
    if not full:
        print("Sample only, use --full for the degree argument")
        return
    assert len(values)==D+1
    digest=sha256()
    # Send each new value through a row of backward differences.
    # On the diagonal nabla^k Phi(start+k) equals Delta^k Phi(start).
    ends=[]
    for k,x in enumerate(values):
        t=x
        for j in range(k):
            t,ends[j]=t-ends[j],t
        ends.append(t)
        assert t>0 if k<=5828 else t==0
        update(digest,t)
    print("Signed hexadecimal diagonal",digest.hexdigest())
    print("Nonzero on 2 through 127, last negative",last)
    print("Positive differences 0 through 5828, zero 5829 through 5999")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    run(parser.parse_args().full)
