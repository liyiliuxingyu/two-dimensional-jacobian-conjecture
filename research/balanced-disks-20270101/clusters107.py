"""Exact checks for G7228--7247. Formal local data, not candidate Keller maps."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, ceil

def capacities():
    samples=0
    for n in range(3,61):
        for b in range(1,n):
            for M in range(1,n-b+1):
                # The strict inequality M>b is forced by rho>E/g.
                if M<=b:
                    continue
                for q in range(1,(n-b)//M+1):
                    assert b*2<n and q*(b+1)<=n-b
                    h=gcd(b,n)
                    assert 3*h<=n
                    samples += 1
    print("affine mass, first coefficient class and denominator samples =",samples)

def positive():
    n=0
    seen=set()
    for u,v,g,N,Z in product(range(2,12),range(2,10),range(1,5),range(2,7),range(1,8)):
        if u<=v or gcd(u,v)!=1:
            continue
        M=(u+v)*g
        for s in range(1,u+1):
            if (u%s and v%s) or (M*N-1)%s or gcd(s,Z)!=1:
                continue
            for b in range(1,N):
                # One center w^d, plus the affine disk of mass b.
                rho=1+Q(M*Z,s)
                d=Q(N*rho-Q(Z,s),N-b)
                if d.denominator!=1:
                    continue
                d=int(d)
                alpha=N*d
                theta=rho-Q(Z,s*N)
                m=N+b
                l=theta.denominator
                f=gcd(N,Z)
                assert d>rho and N%l==0 and N//l==f
                assert b*d+N*theta==alpha
                H=(l*(1-theta)-1)*(N//l)
                L=H+alpha
                assert L==N*(d-theta)+N-f and L>=b*d
                assert (L-(1-m)*alpha)%2==0
                edge=gcd(m,alpha)
                step=gcd(edge,b,f)
                diff=L-(m+edge-2*step)
                assert diff>=0 and diff%2==0
                if m==3:
                    assert b==1 and N==2 and d>2+2*g
                    assert L>=4+2*ceil(Q(g,2))
                    seen.add((d,int(L)))
                    if L==6:
                        assert alpha%3!=0
                if 3*step==m:
                    assert L>=step*(4+2*ceil(Q(g*step,2)))
                n+=1
    print("single positive formal orbit samples =",n)
    print("smallest (d,local cost) for three units =", sorted(seen)[:6])

def quotient():
    cnt=0
    for n in range(3,121):
        for h in range(1,n+1):
            if n%h: continue
            for b in range(1,h+1):
                if h%b or 3*b>n: continue
                low=n+h-2*b
                assert 3*low>=2*n
                high=low if 3*b!=n else max(low,6*b)
                assert 4*high>=3*n
                cnt+=1
    print("directional modulus samples =",cnt)

def split():
    hits=0
    counts={1:0,2:0}
    for g,s,S,Z,r in product(range(1,6),range(1,10),range(5,18),range(1,13),(1,2)):
        if s+2>S: continue
        bound=2+Q((2*S*g-1)*Z,r*s)
        assert bound>2+Q(2*g,r)
        for d in range(3,16):
            if d<bound: continue
            L=2*ceil(Q(d+(r==2),2))
            assert L>=4+2*ceil(Q(g,2))
            counts[r]+=1
            if L==6 and d%3==0 and r==1 and (2*S*g-1)*Z==4*s and (2*S*g-1)%s==0:
                hits+=1
    print("distance checks by r =",counts,"last candidates =",hits)
    assert hits==0

def verify_tree():
    # One-vertex and two-vertex primitive fiber additions, and the three-arm fork.
    n=0
    for m,rest in [(1,[]),(1,[1]),(2,[1]*4),(3,[1]*3),(6,[1,2,3]),(4,[1,1,2])]:
        w=[m]+rest
        assert gcd(*w)==1 and sum(rest)%m==0 and all(m%x==0 for x in rest)
        A=[[-sum(rest)//m]+[1]*len(rest)]
        for i,p in enumerate(rest):
            A.append([1]+[-m//p if j==i else 0 for j in range(len(rest))])
        for a in product(*(range(x+1) for x in w)):
            if not any(a) or list(a)==w: continue
            ab=sum(x*(w[j]-a[j])*A[i][j] for i,x in enumerate(a) for j in range(len(w)))
            assert ab>=1
            n+=1
    print("proper effective splittings with positive intersection =",n)

if __name__=="__main__":
    capacities()
    positive()
    quotient()
    split()
    verify_tree()
    print("PASS - exact arithmetic samples, no global existence assertion")
