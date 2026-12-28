"""Check the short-edge lattice, the gaps and the residual degrees in G3072-3099."""
from math import gcd
from collections import Counter

def ceil_div(a, b):
    return -((-a)//b)

def examine(W, q, d, counts):
    assert (W*q-1)%d==0
    m=W+d
    r=(W*q-1)//d
    p=r+q
    assert gcd(p,q)==gcd(W,r)==gcd(m,W)==1
    assert W*p-m*r==1 and q*m==p*d+1
    counts['parameter rows']+=1
    for H in range(1,W+2):
        u=(m*H-1)%W+1
        a=(m*H-u)//W
        for j in {0,1,r//W,r,p,q,(H+r*u)//W,(H+r*u)//W-1}:
            k=ceil_div(p*H-j,r)
            assert (W*k<m*H)==(H+r*u<=W*j)
            assert (k<=a)==(W*k<m*H)
            if W*j<=r or (d==1 and j==q and H>1):
                assert W*k>=m*H
            counts['roundings']+=1
    if m>800:
        return
    by_index=set()
    for e in range(1,m+1):
        k=ceil_div(p*e,m)
        a=m*k-p*e
        H=W*k-r*e
        assert k==1+r*e//W
        assert 1<=H<=W and 0<=a<m and k==p*H-r*a
        by_index.add((H,a,k))
        counts['spectrum labels']+=1
    by_term={(H,a,p*H-r*a) for H in range(1,W+1) for a in range(m)
             if 1<=p*H-r*a<=p}
    assert by_term==by_index
    if r>W:
        assert len({k for H,a,k in by_index})==m
        H=(-r-1)%W+1
        assert H in (1,W-1)
        assert 1+r//W==(H+r)//W
    if d==2:
        h=(q+1)//2
        assert W==3 and (p,r,m)==(5*h-3,3*h-2,5)
        assert sorted(k for H,a,k in by_index)==[h,q,3*h-1,4*h-2,p]
    if m<=30:
        for e in range(1,m):
            for f in range(1,m-e+1):
                i,j,k=[ceil_div(p*t,m) for t in (e,f,e+f)]
                assert i+j-k in (0,1)
                assert (m*i-p*e)+(m*j-p*f)==m*(i+j-k)+m*k-p*(e+f)
                counts['products']+=1

c=Counter()
for W in (3,6):
    for q in range(2,181):
        for d in range(1,W*q):
            if (W*q-1)%d==0:
                examine(W,q,d,c)
        p=(W+1)*q-1
        for a in range(1,121):
            maxdeg=(p+a)//q
            if a<=2:
                assert maxdeg==W+1
            else:
                assert maxdeg<=W*(a-1)
            c['one-track tails']+=1
for h in range(2,181):
    p=5*h-3
    q=2*h-1
    for a in range(1,121):
        for e in range(2):
            k=(p+a-e*h)//q
            if a==1:
                assert k<=2
            elif a==2:
                assert 2*e+k<=3 or (e,k)==(1,2)
            else:
                assert 2*e+k<=3*(a-1)
            c['two-track tails']+=1
for t in range(1,121):
    for n in range(1,121):
        if (5*t+n)%3:
            continue
        assert (n<=t)==(3*(3*t+n)<=2*(5*t+n))
        if n<t:
            assert n+3<=t
        c['negative counts']+=1
for key in sorted(c):
    print(key,c[key])
