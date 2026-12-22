"""Exact tests of G708-714 on chain data, not examples of Keller pairs."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

def fan(h, w):
    A, B, c = [h,w], [0,1], []
    while A[-1]:
        b = -(-A[-2]//A[-1])
        c.append(b)
        A.append(b*A[-1]-A[-2])
        B.append(b*B[-1]-B[-2])
    assert B[-1]==h and min(c)>=2 and A[-2]==1
    assert all(a*d-b*c0==h for a,b,c0,d in zip(A,B,A[1:],B[1:]))
    return A[1:-1], B[1:-1], c

def determinant(C):
    n = len(C)
    if n==1:
        return C[0][0]
    return sum((-1)**i*C[0][i]*determinant([row[:i]+row[i+1:] for row in C[1:]])
               for i in range(n))

def records(opts, left, start=0, rows=()):
    if left==0:
        yield rows
    elif len(rows)<4:
        for j in range(start,len(opts)):
            cost,a,R,m = opts[j]
            if cost>left:
                break
            yield from records(opts,left-cost,j,rows+((a,R,m),))

def entry(A,B,i,j):
    return min(A[i]*B[j],A[j]*B[i])

def check(h,w0,A,B,c,rows,stats):
    d = len(c)
    # G713 uses order along the chain, not the enumeration cost.
    a,R,m = zip(*sorted(rows))
    t = len(a)
    r = [R[i]//m[i] for i in range(t)]
    k = [A[i] for i in a]
    n0 = [sum(entry(A,B,j,b)*v for b,v in zip(a,R)) for j in range(d)]
    if any(x%h for x in n0):
        return
    n = [x//h for x in n0]
    assert n[0]==1
    if any(n[j]%u for j,u in zip(a,r)):
        return
    beta = [n[j]//u for j,u in zip(a,r)]
    if prod(beta)!=n[-1]:
        return
    for j in range(d):
        assert c[j]*n[j]==(n[j-1] if j else 0)+(n[j+1] if j+1<d else 0)+sum(
            v for b,v in zip(a,R) if b==j)
    D = [prod(v for b,v in zip(a,beta) if b<=j) for j in range(d)]
    # Only keep data with integral principal minors of the full fibre.
    if any(x%y for x,y in zip(n,D)):
        return
    for ell in (0,1):
        w = w0+h*ell
        v = [ell]
        e = [0]*t
        for j in range(d):
            for i in range(t):
                if a[i]==j:
                    val,rem = divmod(1+m[i]*v[j],beta[i])
                    if rem or val<=0:
                        break
                    e[i] = val
            else:
                v.append(c[j]*v[j]-(v[j-1] if j else -1)
                         -sum(e[i]-1 for i in range(t) if a[i]==j))
                continue
            break
        if len(v)!=d+1 or v[-1]!=1:
            continue
        if ell==0:
            if e.count(1)!=1 or R[e.index(1)]!=1 or w==1:
                continue
        elif min(e)<2:
            continue
        assert sum((u-1)*y for u,y in zip(e,k))==w-1
        assert n[-1]==1+sum((x-1)*y for x,y in zip(beta,r))
        for i,b in enumerate(a):
            if beta[i]>1:
                assert r[i]==prod(beta[:i]) and n[b]==D[b]
                assert all(i==j or a[j]!=b or beta[j]==1 for j in range(t))
        z = [F(ell)]
        for j in range(d-1):
            assert n[j]*v[j+1]-n[j+1]*v[j]==D[j]
            z.append(z[-1]+F(1,n[j]*n[j+1]))
        C = [[R[i]*R[j]*z[min(a[i],a[j])]+F(R[i]*(i==j),n[a[i]])
              for j in range(t)] for i in range(t)]
        inv = [[F(n[a[i]]*(i==j),R[i])-F(entry(A,B,a[i],a[j]),h)
                +F(k[i]*k[j],h*w) for j in range(t)] for i in range(t)]
        for i,j in product(range(t),repeat=2):
            assert sum(C[i][l]*inv[l][j] for l in range(t))==(i==j)
        assert determinant(C)==w*prod(m)
        for i in range(t):
            assert sum(u*y for u,y in zip(C[i],k))==w*R[i]
        stats["pole" if ell else "low"] += 1
        stats["rows "+str(t)] += 1
        if any(x>1 for x in m):
            stats["with finite quotient order"] += 1

stats = Counter()
for h in range(2,19):
    for w in range(1,h):
        if gcd(w,h)>1:
            continue
        A,B,c = fan(h,w)
        # Test the inverse entry formula directly by the tridiagonal recurrence.
        for i,j in product(range(len(c)),repeat=2):
            v = c[i]*entry(A,B,i,j)
            if i:
                v -= entry(A,B,i-1,j)
            if i+1<len(c):
                v -= entry(A,B,i+1,j)
            assert v==h*(i==j)
        stats["chains"] += 1
        opts = sorted((a*R,i,R,m) for i,a in enumerate(A)
                      for R in range(1,h//a+1) for m in range(1,R+1) if R%m==0)
        for rows in records(opts,h):
            stats["raw"] += 1
            check(h,w,A,B,c,rows,stats)
assert stats["pole"] and stats["low"] and stats["rows 4"]
print("Coprime h,w0 with 2<=h<=18 and up to four rows:",sorted(stats.items()))
print("All fibre identity checks passed.")
