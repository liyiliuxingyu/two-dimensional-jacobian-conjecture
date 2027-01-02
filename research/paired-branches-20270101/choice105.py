"""G7068--7087. Check repeat selection, equilibrium and sharp local costs."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as comb, product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")

def equalize(s,idx):
    if len(idx)==1:
        return {idx[0]:F(1)},F(s[idx[0]][idx[0]])
    top=max(s[i][j] for i in idx for j in idx if i!=j)
    groups=[]
    for i in idx:
        for c in groups:
            if s[c[0]][i]<top:
                c.append(i)
                break
        else:
            groups.append([i])
    assert len(groups)>1
    sols=[equalize(s,g) for g in groups]
    R=1/sum(1/(top-e) for _,e in sols)
    p={i:w*R/(top-e) for q,e in sols for i,w in q.items()}
    return p,top-R

count=0
for d in product([-3,-1,0],repeat=4):
    for h,k in product([1,3],repeat=2):
        s=[[d[0],h,5,5],[h,d[1],5,5],[5,5,d[2],k],[5,5,k,d[3]]]
        p,eta=equalize(s,list(range(4)))
        assert min(p.values())>0 and sum(p.values())==1
        assert all(sum(p[j]*v for j,v in enumerate(row))==eta for row in s)
        a=min(map(sum,s))
        high=max(map(sum,s))>a
        assert 16*eta>=sum(map(sum,s))
        assert (16*eta>sum(map(sum,s)))==high
        for r in (2,3,5,7):
            def score(t):
                return sum(s[x][y] for i,x in enumerate(t) for y in t[:i])
            best=max(comb(range(4),r),key=score)
            for i,x in enumerate(best):
                val=sum(s[x][y] for j,y in enumerate(best) if j!=i)
                assert 4*val >= (r-1)*a+int(high)
            count+=1
print("Equilibrium and maximizing selections",count)

def floor(x):
    return x.__floor__()
def ceil(x):
    return x.__ceil__()
def hull(N,f):
    h=[]
    for i in range(N+1):
        y=floor(i*f)
        while len(h)>=2:
            a,b=h[-2]
            c,d=h[-1]
            if (i-c)*(d-b)>(y-d)*(c-a):
                break
            h.pop()
        h.append((i,y))
    return h
def cost(N,f):
    H=hull(N,f)
    total=F(N)
    corr=0
    orbits=[]
    for (x,a),(y,b) in zip(H,H[1:]):
        ell=y-x
        g=gcd(ell,b-a)
        orbits += [ell//g]*g
        for j in range(x+1,y+1):
            if j==N:
                break
            u=a+F((b-a)*(j-x),ell)
            assert floor(j*f)<=u<=j*f
            corr += int(u==floor(j*f)<j*f)
            total+=2*(j*f-ceil(u))
    assert total==N+2*corr-2*sum(ceil(j*f)-j*f for j in range(N))
    return total,tuple(orbits),corr

def partitions(n,cap):
    if not n:
        yield ()
    for l in range(1,min(n,cap)+1):
        for tail in partitions(n-l,l):
            yield (l,)+tail

# Optimize independently by listing all orbit lengths. On a length l orbit
# try the largest permitted exponent floor(l*f)/l. A common leading power
# contributes gcd(l,a)-1 additional loss, attainable at exponent (a-1)/l.
# Dropping that numerator a by at least one costs at least l-1, so it
# cannot improve the result even if all equal leading coefficients separate.
def partition_cost(parts,f):
    num=[floor(l*f) for l in parts]
    loss=F(0)
    for i,(l,a) in enumerate(zip(parts,num)):
        loss+=gcd(l,a)+l*(l-1)*(f-F(a,l))
        for t,b in zip(parts[:i],num[:i]):
            loss+=2*l*t*(f-max(F(a,l),F(b,t)))
    return loss

cnt=extra=0
for N in range(1,12):
    for s in range(1,10):
        for a in range(-s,s+1):
            if gcd(a,s)>1:
                continue
            f=F(a,s)
            opt,parts,c=cost(N,f)
            assert partition_cost(parts,f)==opt
            assert opt==min(partition_cost(row,f) for row in partitions(N,N))
            if N%s==0 or N%s==1:
                assert c==0
            extra+=int(c>0)
            cnt+=1
print("Hull versus every orbit-length partition",cnt,"strict corrections",extra)

norm=small=0
for S,g,N,Z in product(range(5,10),range(1,4),range(1,9),range(1,7)):
    d,z=g*N,g*Z
    for s in range(1,10):
        if (S*d-1)%s or gcd(s,z)>1:
            continue
        f=1+F(S*z,s)
        A=N*f-F(Z,s)
        assert A.denominator==1 and gcd(N,int(A))==gcd(N,Z)
        B,_,_=cost(N,f)
        delta=(N-1)*F(Z,s)+gcd(N,Z)-B
        assert delta>=0 and delta%2==0
        if N==1 or Z==1:
            assert delta==0
            small+=1
        norm+=1
print("Normalized chord tests",norm,"unit cases",small)
print("No global Keller map is supplied or inferred by these local checks.")
