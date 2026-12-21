"""G232. Axis data at many boundary points, including boundary nodes."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd, ceil, prod
from tree17 import tables, reconstruct
from axes17 import quotient, branches, is_even_det


def split(G,contacts,b,m):
    """Tag (support with local intersection orders, s, cyclic order)."""
    digits=dict(contacts)
    def visit(slots,cost,prior):
        i=next((j for j in digits if digits[j]),None)
        if i is None:
            yield ()
            return
        if slots<=0 or cost<=0:
            return
        for s in range(1,1+min(digits[i],m-4)):
            for l in range(1,s+1):
                if gcd(s+1,l)>1:
                    continue
                c,_,_,_,z=quotient(s,l)
                if c+1>slots or z>cost:
                    continue
                for u in range(1,1+digits[i]//s):
                    nb=[()]
                    for j in G.child[i]:
                        nb.extend(((j,v),) for v in range(1,digits.get(j,0)//s+1))
                    for extra in nb:
                        if not i and not extra:
                            continue
                        place=((i,u),)+extra
                        t=place,s,l
                        if t<prior:
                            continue
                        for a,v in place:
                            digits[a]-=v*s
                        for rest in visit(slots-1-c,cost-z,t):
                            yield (t,)+rest
                        for a,v in place:
                            digits[a]+=v*s
    yield from visit(b,m-1-b,())


def slopes(G,J,c,tags):
    """At each vertex there is a unique direction in which height decreases."""
    edge=Counter()
    for v,s,l in tags:
        if len(v)>1:
            (i,a),(j,b)=v
            edge[i,j]+=s*a
            edge[j,i]+=s*b
    for i in range(1,G.u):
        j=G.parent[i]
        mi=G.mass[i]
        upper=G.mass[j]*(1-c[i])+mi*(c[j]-1)-mi*edge[i,j]
        if upper<=0:
            return False
        debt=0
        for a in G.child[i]:
            value=mi*(1-c[a])+G.mass[a]*(c[i]-1)+mi*edge[i,a]
            assert value>0
            if value%mi:
                debt+=value
        if debt>upper:
            return False
    return True


def coords(G,row):
    # Inverse matrix on the special tree from weighted resistance on common paths.
    p,q,_,m,*_=row
    a=G.mass
    val=[Q(p*q,m)]
    for i in range(1,G.u):
        j=G.parent[i]
        val.append(val[j]-Q(1,a[i]*a[j]))
    def pairing(i,j):
        while i!=j:
            if i>j:
                i=G.parent[i]
            else:
                j=G.parent[j]
        return val[i]
    return tuple(tuple(a[i]*a[j]*pairing(i,j) for j in range(G.u))
                 for i in range(G.u))


def single_sequences(v,delta):
    if len(v)==1:
        a=v[0][1]
        return tuple((a,steps) for steps in branches(a,delta))
    a,b=[pair[1] for pair in v]
    g=gcd(a,b)
    twice=2*delta-(a*b-a-b+g)
    if twice<0:
        return ()
    assert twice%2==0
    return tuple((g,steps) for steps in branches(g,twice//2))


def match(tags,data):
    n=len(tags)
    S=[s for v,s,l in tags]
    A=[[0]*n for i in range(n)]
    rem=[item[3] for item in data]
    allowed=[]
    for i,j in combinations(range(n),2):
        a,b=tags[i][0],tags[j][0]
        if tuple(dict(a))!=tuple(dict(b)):
            continue
        if len(a)==1:
            allowed.append((i,j))
        else:
            (_,u),(_,v)=a
            (_,r),(_,t)=b
            y=min(u*t,v*r)
            A[i][j]=A[j][i]=y
            rem[i]-=y*S[j]
            rem[j]-=y*S[i]
            if u*t==v*r:
                allowed.append((i,j))

    def rec(edges):
        if min(rem)<0:
            return
        if not edges:
            if max(rem)==0:
                yield tuple(map(tuple,A))
            return
        (i,j),*tail=edges
        hi=min(rem[i]//S[j],rem[j]//S[i])
        lo=0 if any(i in uv for uv in tail) else hi
        for d in range(lo,hi+1):
            rem[i]-=d*S[j]
            rem[j]-=d*S[i]
            A[i][j]+=d
            A[j][i]+=d
            yield from rec(tail)
            A[i][j]-=d
            A[j][i]-=d
            rem[i]+=d*S[j]
            rem[j]+=d*S[i]
    yield from rec(allowed)


def check_gram(G,b,tags,theta,data,A):
    n=len(tags)
    chain=[quotient(s,l) for v,s,l in tags]
    rank=b-n-sum(q[0] for q in chain)
    M=[[theta[i][j]-(A[i][j] if i!=j else data[i][1]+chain[i][3])
        for j in range(n)] for i in range(n)]
    d=abs(G.det)*prod(l for v,s,l in tags)
    for i in range(n):
        v=M[i][i]
        if v<=0:
            return False
        d*=v
        for j in range(i+1,n):
            for k in range(i+1,n):
                M[j][k]-=M[j][i]*M[k][i]/v
    return is_even_det(d,rank)


def profiles(G,b,c,tags,W,T):
    n=len(tags)
    s=[o[1] for o in tags]
    theta=[[sum(t*u*T[i][j] for i,t in v for j,u in w)
            for w,_,_ in tags] for v,_,_ in tags]
    cross=[sum(z*e for z,e in zip(a,s)) for a in theta]
    R=W-b
    chain=[quotient(a,l) for v,a,l in tags]
    target=R-sum(q[2] for q in chain)
    slack=G.proj-10+G.n+b
    assert sum(d*e for d,e in zip(cross,s))==R+slack
    p=[sum(c[j]*x for j,x in v) for v,a,l in tags]
    lo=[ceil(Q(a*(p[i]-2)+chain[i][1],a+1)) for i,a in enumerate(s)]
    spare=target-sum(w*a for w,a in zip(lo,s))
    if spare<0:
        return
    def rec(i,extra,items):
        if i==n:
            if not extra:
                for A in match(tags,items):
                    if check_gram(G,b,tags,theta,items,A):
                        yield items,A
            return
        v,a,l=tags[i]
        bound=ceil(theta[i][i]-chain[i][3])
        for w in range(lo[i],lo[i]+extra//a+1):
            low=p[i]-2-w
            high=min(bound,1+(w-chain[i][1])//a)
            for d in range(low,high,2):
                delta=(d-low)//2
                if not single_sequences(v,delta):
                    continue
                if n>1 or l>1:
                    det=abs(G.det)*(slack*(theta[i][i]-d)-(cross[i]-w)**2)
                    if det<=0 or not is_even_det(det,b-2):
                        continue
                curr=w,d,delta,w-a*d-chain[i][1]
                if i and tags[i-1]==tags[i] and curr<items[-1]:
                    continue
                yield from rec(i+1,extra-a*(w-lo[i]),items+(curr,))
    yield from rec(0,spare,())


def scan():
    stats=defaultdict(Counter)
    for idx,lab,row,G,ranks,items in tables():
        p,q,h,m,*_=row
        T=coords(G,row)
        count=stats[lab]
        for t,term in enumerate(items):
            J,c,top=reconstruct(row,G,term)
            W=10-G.n+sum(x*(z+k) for x,z,k in zip(c,J,G.K))
            for b in ranks:
                if b>top:
                    continue
                count['load ranks']+=1
                for tags in split(G,term,b,m):
                    if len(tags)==1 and 2*(tags[0][1]+1)>m:
                        continue
                    if all(s==1 for v,s,l in tags) and m-1-b>q*h:
                        continue
                    count['tags']+=1
                    if not slopes(G,J,c,tags):
                        continue
                    count['leading']+=1
                    for data,A in profiles(G,b,c,tags,W,T):
                        count['profiles']+=1
                        yield idx,t,lab,G,b,J,c,tags,data,A
    for lab,counts in stats.items():
        print(lab,sorted(counts.items()))


def inspect():
    size=Counter()
    for idx,t,lab,G,b,J,c,tags,data,A in scan():
        size[lab,len(tags)]+=1
        print('case',idx,t,lab,b,tags,data,A)
        print('tree',G.sq,G.mass,G.parent,c)
        # Check the projection used for each retained case against elimination.
        det,vec=G.solve(list(J))
        assert det==G.det
        assert sum(x*y for x,y in zip(vec,J))==G.proj+sum((j+k)*z for j,k,z in zip(J,G.K,c))
    print(sorted(size.items()))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    inspect()
