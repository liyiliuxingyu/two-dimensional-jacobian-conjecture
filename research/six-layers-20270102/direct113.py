"""Second reconstruction. Expand X^h s^l at t=0 before extracting rows.
No imports from the layer solver or from the search and table verifiers.
"""
from pathlib import Path
from math import comb
from struct import pack,unpack
from functools import lru_cache

p=29
home=Path(__file__).resolve().parent
table={k:list(map(int,s.split())) for k,s in
       (line.split("\t") for line in (home/"points99.tsv").read_text("ascii").splitlines())}
H=table["H"]
n=len(H)-1
assert n==99 and H[-1]==1
def digits(a,d=n):return unpack("<%dI"%d,a.to_bytes(d*4,"little"))
def num(L):return int.from_bytes(pack("<%dI"%len(L),*L),"little")
def red(a):return num([x%p for x in digits(a)])
def dot(it):return red(sum(it))
def sc(a,c):return red(a*(c%p))
# Fast division by a monic polynomial using its reciprocal at infinity.
# The modulus is unreduced inside a single sum of products of small digits.
rec=[1]
for j in range(1,n-1):
    rec.append(-sum(rec[i]*H[n-j+i] for i in range(j))%p)
invH=num(rec)
mask=(1<<(32*n))-1
hhat=num(H[:-1])
assert 2*n*(p-1)**2<2**32
def prod(a,b):
    if not a or not b:return 0
    if a==1 or b==1:return a*b
    x=a*b
    if x<=mask:return red(x)
    hi=num(digits(x>>(32*n),n-1)[::-1])
    r=digits((hi*invH)&(mask>>32),n-1)
    negq=num([(-v)%p for v in reversed(r)])
    return red((x+negq*hhat)&mask)

@lru_cache(None)
def inv(a):
    assert a
    # Track the coefficient of a while eliminating the leading term.
    x=list(digits(a)); y=H[:]
    A=1; B=0; X=1<<32
    while x and not x[-1]:x.pop()
    while len(x)>1:
        assert y
        if len(x)<len(y):
            x,y,A,B=y,x,B,A
        d=len(x)-len(y)
        t=-x[-1]*pow(y[-1],-1,p)%p
        for j,c in enumerate(y):x[j+d]=(x[j+d]+t*c)%p
        while x and not x[-1]:x.pop()
        A=red(A+t*prod(B,prod(X**(d//2),X**(d-d//2))))
        if not x:x,y,A,B=y,x,B,A
    assert len(x)==1
    z=sc(A,pow(x[0],-1,p))
    assert prod(z,a)==1
    return z

# Solve with several right hand sides by forward elimination and back substitution.
def solve(M,U):
    d=len(M); m=len(U[0])
    assert len(U)==d and all(len(x)==d for x in M) and all(len(x)==m for x in U)
    A=[r+t for r,t in zip(M,U)]
    det=1
    for j in range(d):
        for k in range(j,d):
            if A[k][j]:
                try:v=inv(A[k][j])
                except AssertionError:continue
                break
        else:raise ValueError("unit pivot missing")
        if k!=j:
            A[j],A[k]=A[k],A[j]
            det=sc(det,-1)
        det=prod(det,A[j][j])
        A[j]=[prod(v,x) for x in A[j]]
        for k in range(j+1,d):
            if A[k][j]:
                t=sc(A[k][j],-1)
                A[k]=[red(x+prod(t,y)) for x,y in zip(A[k],A[j])]
    for j in reversed(range(d)):
        for k in range(j):
            t=sc(A[k][j],-1)
            A[k]=[red(x+prod(t,y)) for x,y in zip(A[k],A[j])]
    ans=[r[d:] for r in A]
    for i in range(d):
        for k in range(m):
            assert dot(prod(M[i][j],ans[j][k]) for j in range(d))==U[i][k]
    assert prod(det,inv(det))==1
    return ans,det

g=[1,1]+[num(table["g"+str(i)]) for i in range(2,6)]
f=[1]
for i in range(1,13):
    f.append(sc(dot(((18*j-7*i)%p)*prod(g[j],f[i-j])
                    for j in range(1,min(i,5)+1)),pow(7*i,-1,p)))
assert not any(f[9:])
seed={(K,0,3*K-4*i):v for K,arr in [(11,f[:9]),(7,g)] for i,v in enumerate(arr)}
samples=[(1,0,0),(1,1,0),(1,2,0),(1,3,0),(1,0,1),(1,1,1),(1,0,2)]
def cols(K,i):
    return [(K,i,h) for h in range(1,3*K+1) if (11*h+i-K)%4==0]
def order(K,i,h):
    a,b=divmod(11*h+i-K,4)
    assert b==0 and a>=0
    return a

# J(X,s) coefficient from h*l_G-l_F*m with the factor 4 restored.
def jacterms(i):
    omit=[0,50,47,48,41,46,51][i]
    rows={e:[] for e in range(1,54) if (e-i-1)%4==0 and e!=omit}
    for j in range(i+1):
        for a in cols(11,j):
            for b in cols(7,i-j):
                e=a[2]+b[2]-1
                c=a[2]*order(*b)-b[2]*order(*a)
                if c and e!=omit:rows[e].append(((4*c)%p,a,b))
    return list(rows.values())

# Extract the coefficient of (-P)^r t^(11-i-r) from
# (z^3/t + b z^2 - ell)^h z^(-l) at z=C-dt+Bt^2-Pt^3.
# A power of ell lowers weight by 11 and is never needed at these orders.
def chartterms(i,r):
    out=[]
    for j in range(i+1):
        for key in cols(11,j):
            h=key[2]; l=order(*key)
            for v in range(min((i-j)//3,h)+1):
                m=3*h-l-v
                if m<r:continue
                for c in range(m-r+1):
                    for a in range(m-r-c+1):
                        e=m-r-c-a
                        if 3*r+e+2*a-h+v!=11-i-r:continue
                        assert i-j==3*v+4*c+2*a+3*e
                        t=comb(h,v)*comb(m,r)*comb(m-r,c)*comb(m-r-c,a)*(-1)**e
                        out.append((t%p,(key,)+("b",)*v+("C",)*c+("B",)*a+("d",)*e))
    return out
def evaluate(L,D):
    s=0
    for c,keys in L:
        t=1
        for key in keys:
            t=prod(t,D.get(key,0))
            if not t:break
        s+=t*c
    return red(s)
def matrows(D,J,C,i):
    rows=[dot(c*prod(D.get(a,0),D.get(b,0)) for c,a,b in L) for L in J]
    rows.extend(evaluate(L,D) for L in C)
    if i==4:rows.append(D.get((11,4,21),0))
    return rows
def transpose(A):return [list(x) for x in zip(*A)]

def check():
    current=[seed.copy() for _ in samples]
    R=[[] for _ in samples]
    dets=[]
    for i in range(1,7):
        names={2:["B"],3:["b","d"],4:["C"]}.get(i,[])+cols(11,i)+cols(7,i)
        if i<=3:
            fixed=(7,i,17+i)
            names.remove(fixed)
            for D,w in zip(current,samples):D[fixed]=w[i-1]
        J=jacterms(i)
        # Numbers here denote exponents of P, not exponents of p.
        take=[[],[],[10],[9,10],[9,10],[7],[6]][i]
        keep=[[],[],[],[],[8],[8,9],[7,8,9]][i]
        C=[chartterms(i,r) for r in take]
        M=transpose([matrows({**seed,name:1},J,C,i) for name in names])
        rhs=transpose([[sc(x,-1) for x in matrows(D,J,C,i)] for D in current])
        ans,det=solve(M,rhs)
        dets.append(det)
        print("layer",i,"columns",len(names),"powers",*take,"det0",digits(det)[0])
        for j,(D,w) in enumerate(zip(current,samples)):
            D.update({key:ans[a][j] for a,key in enumerate(names)})
            assert not any(matrows(D,J,C,i))
            for r in keep:
                t=evaluate(chartterms(i,r),D)
                if i==4:R[j].extend([sc(t,w[0]**2),sc(t,w[1])])
                else:R[j].append(sc(t,w[0] if i==5 else 1))
    L=[[x**6,x**4*y,x*x*y*y,y**3,x**3*z,x*y*z,z**2] for x,y,z in samples]
    M,det=solve(L,R)
    print("interpolation determinant",digits(det)[0])
    M=transpose(M)
    for row in M:print(*[digits(v)[0] for v in row])
    zero=[[0] for _ in M]
    dets.append(solve(M,zero)[1])
    stored=(home/"layers.log").read_text("utf8").split("determinant coefficient vectors\n")[1].splitlines()[:7]
    assert len(stored)==len(dets)==7
    for i,(a,s) in enumerate(zip(dets,stored),1):
        x=num(["0123456789abcdefghijklmnopqrs".index(t) for t in s])
        assert len(s)==n and a==x
        print("det",i,"equal",a==x,"value at zero",digits(a)[0])
    return dets,M,current
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    check()
    print("PASS - direct substitution and interpolation")
