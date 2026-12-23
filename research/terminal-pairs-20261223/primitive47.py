"""Check the paired antiderivatives over prime and nonprime residue fields."""
from itertools import combinations
from math import comb
from sympy import isprime, primitive_root, factorint

def check(h,P):
    # Elements of F_{P^f} are coded as base P integers. For f>1 use F_P[i],
    # i^2=-1 and P=3 mod 4. Avoid assuming conjugation fixes a prime.
    f = 1 if (P-1)%h==0 else 2
    assert isprime(P) and h<P and (P**f-1)%h==0
    if f>1:
        assert P%4==3
    def plus(x,y):
        return (x%P+y%P)%P+P*((x//P+y//P)%P)
    def times(x,y):
        b,a=divmod(x,P)
        d,c=divmod(y,P)
        return (a*c-b*d)%P+P*((a*d+b*c)%P)
    def power(x,n):
        t=1
        while n:
            if n%2:
                t=times(t,x)
            x=times(x,x)
            n//=2
        return t
    z=next(x for x in range(1,P**f) if power(x,h)==1 and
           all(power(x,h//w)!=1 for w in factorint(h)))
    U=[power(z,i) for i in range(h)]
    assert len(set(U))==h
    v=[[U[P*i*j%h] for j in range(h)] for i in range(h)]
    def order(q):
        # repeated synthetic division at t=1
        n=0
        while q:
            a=0
            tmp=[]
            for i in q[::-1]:
                a=plus(a,i)
                tmp.append(a)
            if a:
                return n
            n+=1
            q=tmp[:-1][::-1]
        raise AssertionError("zero polynomial")
    total=na=nb=nc=high=0
    witness=None
    for r in range(1,(h-1)//2+1):
        for X in combinations(range(1,h),r):
            pos=[0]*h
            for a in X:
                pos=list(map(plus,pos,v[a]))
            for Y in combinations([i for i in range(1,h) if i not in X],r):
                D=pos[:]
                for b in Y:
                    D=[plus(i,times(P-1,j)) for i,j in zip(D,v[b])]
                assert D[0]==0
                H=[0]+[times(D[i],pow(i,-1,P)) for i in range(1,h)]
                G=[0]+[times(D[i],pow(h-i,-1,P)) for i in range(1,h)]
                W=list(map(plus,H,G))
                j=order(D)
                a,b=order(H),order(G)
                assert j>0
                assert a in (0,j+1) and b in (0,j+1)
                assert all(times(i,W[i])==times(h,G[i]) for i in range(h))
                if a and b:
                    assert order(W)==j+2 and j+2<=h-2
                    nc+=1
                    high+=j>=2
                elif a and not b and witness is None:
                    witness=X,Y,H,G
                na+=bool(a)
                nb+=bool(b)
                total+=1
    assert na==nb
    assert total==sum(comb(h-1,2*r)*comb(2*r,r) for r in range(1,(h-1)//2+1))
    print("h P f signs zeros(H),zeros(H*),both,both with j>=2:",h,P,f,total,na,nb,nc,high)
    if witness is not None:
        print("one-sided vanishing example, root",z,*witness[:2])
for pair in [(5,11),(6,7),(7,29),(8,11),(9,19),(10,11),(11,23),(12,23)]:
    if (pair[1]**2-1)%pair[0]==0:
        check(*pair)
new=both=old=0
symmetric=[]
for c in range(4,10001):
    D=2*(c-1)**2-1
    P=max(factorint(D))
    k=2*c-1
    if P*P>D:
        assert P>c-1 and D//P<2*c
        new+=1
        if P<=k and len(symmetric)<12:
            symmetric.append((c,P,D//P))
    if P>k:
        assert P*P>D and D//P<c
        both+=1
    if P>2*k:
        old+=1
print("symmetric, both, previous both, 4..10000:",new,both,old)
print("additional symmetric examples (c,P,h when L=1)",symmetric)
