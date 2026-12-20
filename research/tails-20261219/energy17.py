"""Independent traversal of the adjunction equality G226b. No search over w."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as Q
from functools import cache
from io import StringIO
from itertools import combinations, product
from math import gcd,isqrt,lcm,prod
from inverse17 import inverse
from resolve17 import records
from tree17 import tables


@cache
def chain(s,l):
    if l==1:
        return 0,0,0,Q(0),s
    # Use only the negative continued fraction and the adjunction recurrence.
    e=s+1
    u,v=l,pow(-e,-1,l)
    r=Q(v,u)
    head=(e*v+1)//u-1
    before,now=e,head+1
    count=K=0
    while v:
        k=(u+v-1)//v
        u,v=v,k*v-u
        count+=1
        assert now>=2
        K+=(k-2)*(now-1)
        before,now=now,k*now-before
    assert u==now==1
    return count,head,K,r,s if l==s else s+1-count


@cache
def open_debt(g,w):
    if g==1:
        return w==0
    for a in range(1,(w+g-1)//(g-1)+1):
        h=gcd(g,a)
        if h<g:
            z=w-(g*a-g-a+h)
            if z>=0 and open_debt(h,z):
                return True
    return False


@cache
def possible(orders,delta):
    if len(orders)==1:
        return open_debt(orders[0],2*delta)
    a,b=orders
    g=gcd(a,b)
    w=2*delta-a*b+a+b-g
    return w>=0 and open_debt(g,w)


def even(x,r):
    assert r>=0 and int(x)==x
    a=int(x)
    if a<=0:
        return False
    if r==0:
        return isqrt(a)**2==a
    return (a%2==0) if r%2 else ((a-(-1)**(r//2))%4==0 or a%4==0)


def types(contacts,G,m,b,onepoint):
    # Choose type multiplicities from the complete local list. Cover the
    # greatest remaining index each time, independently of the primary order.
    f=dict(contacts)
    def containing(i):
        if onepoint or i!=0:
            yield (i,)
        if not onepoint and i and G.parent[i] in f:
            yield (G.parent[i],i)
    def options(i):
        for support in containing(i):
            for v in product(*(range(1,f[j]+1) for j in support)):
                for s in range(1,1+min(m-4,*(f[j]//a for j,a in zip(support,v)))):
                    for l in range(1,s+1):
                        if gcd(s+1,l)==1:
                            yield tuple(zip(support,v)),s,l
    def search(capacity,cost,above,partial):
        i=max((j for j in f if f[j]>0),default=-1)
        if i==-1:
            if len(partial)>1 or 2*(partial[0][1]+1)<=m:
                key=(lambda a:(a[1],a[0],a[2])) if onepoint else None
                yield tuple(sorted(partial,key=key))
            return
        if capacity<=0 or cost<=0:
            return
        for t in options(i):
            v,s,l=t
            if above and above[0][-1][0]==i and t>above:
                continue
            n,_,_,_,loss=chain(s,l)
            if n+1>capacity or loss>cost:
                continue
            for j,a in v:
                f[j]-=s*a
            yield from search(capacity-n-1,cost-loss,t,partial+(t,))
            for j,a in v:
                f[j]+=s*a
    yield from search(b,m-1-b,None,())


def gram(T,data,orders,A,qs,d,b):
    n=len(data)
    D=lcm(*(l for l in orders),*(v.denominator for R in T for v in R))
    X=[[int(D*(T[i][j]-(data[i][1]+qs[i][3] if i==j else A[i][j])))
        for j in range(n)] for i in range(n)]
    previous=1
    for i in range(n):
        pivot=X[i][i]
        if pivot<=0:
            return False
        for j in range(i+1,n):
            for k in range(i+1,n):
                X[j][k]=(pivot*X[j][k]-X[i][j]*X[i][k])//previous
        previous=pivot
    return even(Q(d*prod(orders)*previous,D**n),b-n-sum(v[0] for v in qs))


def energy(tags,b,d,M,c,R,onepoint):
    n=len(tags)
    V,S,L=zip(*tags)
    support=[tuple(j for j,a in v) for v in V]
    order=[tuple(a for j,a in v) for v in V]
    Qs=[chain(s,l) for s,l in zip(S,L)]
    P=[sum(c[j]*a for j,a in v) for v in V]
    T=[[Q(sum(M[i][j]*a*u for i,a in v for j,u in w),d)
        for w in V] for v in V]
    W=[sum(r*s for r,s in zip(line,S)) for line in T]
    slack=sum(r*s for r,s in zip(W,S))-R
    assert slack>0
    E=lcm(*(s+1 for s in S))
    coeff=[s*(E//(s+1)) for s in S]
    budget=E*(R-sum(q[2] for q in Qs))
    budget-=sum(coeff[i]*(s*(P[i]-2)+Qs[i][1]) for i,s in enumerate(S))
    # Assign the mandatory contacts before varying the optional intersections.
    edges=[[] for _ in V]
    A=[[0]*n for _ in V]
    for i,j in combinations(range(n),2):
        if support[i]!=support[j]:
            continue
        w=coeff[i]*S[j]+coeff[j]*S[i]
        if len(order[i])==1:
            base=int(onepoint)
            more=True
        else:
            a,z=order[i]
            u,v=order[j]
            base=min(a*v,u*z)
            more=a*v==u*z
        budget-=base*w
        A[i][j]=A[j][i]=base
        if more:
            edges[i].append((j,w,base))

    def vertex(i,cost,data):
        if cost<0:
            return
        if i==n:
            if cost==0 and gram(T,data,L,A,Qs,d,b):
                yield data,tuple(map(tuple,A))
            return
        s=S[i]
        def assign(pos,rem):
            if pos<len(edges[i]):
                j,w,base=edges[i][pos]
                for t in range(rem//w+1):
                    a=base+t
                    if onepoint:
                        for k in range(i):
                            x,y,z=sorted((A[k][i]*order[j][0],A[k][j]*order[i][0],a*order[k][0]))
                            if x!=y:
                                break
                        else:
                            A[i][j]=A[j][i]=a
                            yield from assign(pos+1,rem-w*t)
                    else:
                        A[i][j]=A[j][i]=a
                        yield from assign(pos+1,rem-w*t)
                A[i][j]=A[j][i]=base
                return
            others=sum(z*r for z,r in zip(A[i],S))
            price=2*s*coeff[i]
            lo=rem//price if i+1==n else 0
            for delta in range(lo,1+rem//price):
                x,frac=divmod(P[i]-2+2*delta-others-Qs[i][1],s+1)
                if x+Qs[i][3]>=T[i][i]:
                    break
                if frac or not possible(order[i],delta):
                    continue
                w=P[i]-2+2*delta-x
                item=(w,x,delta,others)
                if i and tags[i]==tags[i-1] and data[-1]>item:
                    continue
                if n>1 or L[i]>1:
                    if not even(d*((T[i][i]-x)*slack-(W[i]-w)**2),b-2):
                        continue
                yield from vertex(i+1,rem-price*delta,data+(item,))
        yield from assign(0,cost)
    yield from vertex(0,budget,())


def test_slope(tags,c,G):
    # Test rational orders directly at every incident node.
    h=[Q(c[i]-1,u) for i,u in enumerate(G.mass)]
    for i,x in enumerate(h[1:],1):
        total=Q(0)
        for j in G.adj[i]:
            order=G.mass[j]*(x-h[j])
            order+=sum(s*dict(v)[i] for v,s,l in tags if i in dict(v) and j in dict(v))
            if j==G.parent[i]:
                if order>=0:
                    return False
                total+=order
            elif order.denominator>1:
                total+=order
        if total>0:
            return False
    return True


def inspect():
    stats=Counter()
    for label,row,G,b,items in records():
        d,M=inverse(G)
        found=set()
        for tags in types(((G.root,G.H),),G,row[3],b,True):
            if len(tags)==1 and tags[0][0][0][1]==1:
                continue
            if all(s==1 for v,s,l in tags) and row[3]-1-b>row[1]*row[2]:
                continue
            short=tuple((s,v[0][1],l) for v,s,l in tags)
            for data,A in energy(tags,b,d,M,G.poles,G.weight-b,True):
                found.add((short,data,A))
        assert found==set(items) and len(found)==len(items),(label,b,len(found),len(items))
        stats.update(len(t) for t,z,A in found)
    print("K0 exact match",sorted(stats.items()),sum(stats.values()))
    unfiltered=Counter()
    remaining=set()
    trials=0
    for idx,lab,row,G,ranks,loads in tables():
        d,M=inverse(G)
        p,q,h,m=row[:4]
        for pos,term in enumerate(loads):
            I=dict(term)
            c=[sum(a*(I.get(i,0)+G.sq[i]+2) for i,a in enumerate(v)) for v in M]
            assert all(x%d==0 for x in c)
            c=[x//d for x in c]
            start=10-G.n+sum(a*(I.get(i,0)-G.sq[i]-2) for i,a in enumerate(c))
            # The bound is exactly the one in G231b.
            top=10-G.n-sum(a*(g+2) for a,g in zip(c,G.sq))
            top+=sum(t*(2+Q(c[j]-2,2 if c[j]>=2 else min(t+1,m-3))) for j,t in term)
            for b in ranks:
                if b>top:
                    continue
                for tags in types(term,G,m,b,False):
                    if all(s==1 for v,s,l in tags) and m-1-b>q*h:
                        continue
                    trials+=1
                    for data,A in energy(tags,b,d,M,c,start-b,False):
                        unfiltered[lab]+=1
                        if test_slope(tags,c,G):
                            remaining.add((idx,pos,b,tags,data,A))
    print("K1 before slopes",trials,sorted(unfiltered.items()),sum(unfiltered.values()))
    from many17 import scan
    with redirect_stdout(StringIO()):
        true=[(i,t,b,tags,data,A) for i,t,l,G,b,J,c,tags,data,A in scan()]
    assert set(true)==remaining and len(remaining)==len(true)
    print("K1 exact match",sorted(Counter(key[0] for key in remaining).items()),len(true))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    inspect()
