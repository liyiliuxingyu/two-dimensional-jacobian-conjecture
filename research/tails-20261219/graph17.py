"""Weighted chain and arm construction for G222--223. Exact arithmetic only."""
from fractions import Fraction as Q
from math import gcd, ceil
from collections import Counter
from functools import cache
from rebuild17 import cases


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def fan(a,b):
    """Unique regular subdivision with self intersections at most -2."""
    assert gcd(*a)==gcd(*b)==1 and det(a,b)>0
    seq = [a]
    while (n:=det(a,b))>1:
        j, = [i for i in range(1,n) if (b[0]+i*a[0])%n==0 and (b[1]+i*a[1])%n==0]
        a = ((b[0]+j*a[0])//n,(b[1]+j*a[1])//n)
        assert det(seq[-1],a)==1 and det(a,b)==j
        seq.append(a)
    seq.append(b)
    assert all(det(x,z)>=2 for x,z in zip(seq,seq[2:]))
    return seq


@cache
def arm(order,j):
    """The vector (1,0) corresponds to the main curve on the uniformizer."""
    if order==1:
        return ()
    a,b = (order,0),(pow(j,-1,order),1)
    out = []
    while b[0]:
        k = ceil(Q(a[0],b[0]))
        assert k>=2 and det(a,b)==order and (b[0]*j-b[1])%order==0
        out.append((k,Q(b[0],order),Q(b[1],order)))
        a,b = b,(k*b[0]-a[0],k*b[1]-a[1])
    assert b==(0,order)
    return tuple(out)


def arms(p,q,piece):
    A,B,(t,n,f,g,G) = piece
    for v,w,side in ((q,p,A),(p,q,B)):
        for z in side:
            assert v*t%z==0 and gcd(v*t//z,w*t)==1
            yield arm(v*t//z,w*t)


def arc(t1,t2,f1,f2,p,q,M1,M2):
    """s=n_i=1, g0=0. Produce left, right and balanced primitive lattice points."""
    a,b = t1*f1,t2*f2
    h = a+b
    top = p*q*(Q(t2*t1,M1)+Q(t1*t2,M2))
    for n in range(1,ceil(top)):
        if n*f1*f2 >= (p+q)*h:
            break
        for i in range(t1):
            if gcd(i,t1)>1 or (n+i*t2)%t1:
                continue
            j = (n+i*t2)//t1
            if gcd(j,t2)>1:
                continue
            slope = Q(i*f1+j*f2,h)
            d = slope.denominator
            if a%d==0:
                continue
            z = (d,slope.numerator)
            left,right = (t1,i),(t2,j)
            assert det(left,z)*f1==det(z,right)*f2
            yield n,left,z,right


def chain(t,k):
    """Descending chain after a single main component."""
    a,b=t,k
    out=[]
    while b:
        c=ceil(Q(a,b))
        assert c>=2
        out.append(b)
        a,b=b,c*b-a
    return out


class Graph:
    def __init__(self):
        self.sq=[]
        self.names=[]
        self.mu=[]
        self.poles=[]
        self.adj=[]

    def vertex(self,label,sq,mu,c=None,prev=None):
        v = len(self.sq)
        self.sq.append(sq)
        self.names.append(label)
        self.mu.append(Q(mu))
        self.poles.append(c)
        self.adj.append(set())
        if prev is not None:
            self.adj[prev].add(v)
            self.adj[v].add(prev)
        return v

    def main(self,p,q,idx,piece):
        t = piece[2][0]
        for j,row in enumerate(arms(p,q,piece)):
            prev=idx
            for i,(k,alpha,beta) in enumerate(row):
                c = 1+(p+q)*t*alpha-beta
                assert c.denominator==1 and c>=2
                prev = self.vertex("A%d.%d.%d"%(idx,j,i),-k,t*alpha,int(c),prev)
        M = sum(piece[0])
        numerator = Q(M,t*p*q) - sum(self.mu[y] for y in self.adj[idx])
        self.sq[idx] = numerator/t

    def mul(self,v):
        return [self.sq[i]*w+sum(v[j] for j in self.adj[i]) for i,w in enumerate(v)]

    def solve(self,source):
        # Exact Gaussian elimination with row pivoting.
        n = len(self.sq)
        a = [[Q(self.sq[i] if i==j else int(j in self.adj[i])) for j in range(n)]
             +[Q(source[i])] for i in range(n)]
        determinant=Q(1)
        for j in range(n):
            k=next(i for i in range(j,n) if a[i][j])
            if k!=j:
                a[j],a[k]=a[k],a[j]
                determinant*=-1
            pivot=a[j][j]
            determinant*=pivot
            a[j]=[x/pivot for x in a[j]]
            for i in range(n):
                if i!=j and (x:=a[i][j]):
                    a[i]=[u-x*v for u,v in zip(a[i],a[j])]
        result = [a[i][-1] for i in range(n)]
        assert self.mul(result)==source
        return determinant,result

    def finish(self,p,q,h,m,budget,where=None,H=None):
        self.root=where
        self.H=H
        if any(Q(c).denominator!=1 for c in self.sq):
            return False
        self.sq=list(map(int,self.sq))
        self.n=len(self.sq)
        self.K=[-2-x for x in self.sq]
        self.det,k=self.solve(self.K)
        assert (-1)**(self.n-1)*self.det>0
        self.proj=sum(a*b for a,b in zip(self.K,k))
        self.minrank=max(1,11-self.n-ceil(self.proj))
        if where is not None:
            assert all(c>=2 for c in self.poles)
            assert self.mu[where]*H==h
            J=[int(i==where)*H for i in range(self.n)]
            assert self.mul(self.poles)==[y-x for x,y in zip(self.K,J)]
            self.c=self.poles[where]
            self.weight=10-self.n+sum(x*y for x,y in zip(self.K,self.poles))+H*self.c
            assert self.weight==10-self.n+2*H*self.c-sum(x*y for x,y in zip(self.mul(self.poles),self.poles))
            det,rz=self.solve(J)
            self.bound=sum(x*y for x,y in zip(rz,J))
            assert self.bound==self.proj+self.weight+self.n-10
        assert sum(x*y for x,y in zip(self.mu,self.mul(self.mu)))==Q(m,p*q)
        self.maxrank=budget
        return True


def graphs(row,rec):
    p,q,h,m,H,A,B=row
    pieces,s,g0,K=rec
    assert K==0 and g0==0 and len(pieces)<=2
    if len(pieces)==1:
        a,b,(t,n,f,ga,gb)=pieces[0]
        assert n==s and t%s==0
        for v in range(t):
            if gcd(v,t)!=s:
                continue
            G=Graph()
            G.vertex("S",None,t,1+(p+q)*t)
            seq=[t]+chain(t,v)+[0]
            for i in range(1,len(seq)-1):
                k,r=divmod(seq[i-1]+seq[i+1],seq[i])
                assert not r and k>=2
                G.vertex("L%d"%i,-k,seq[i],None,i-1)
            G.main(p,q,0,pieces[0])
            G.data=("single",v)
            if G.finish(p,q,h,m,m-2,*( (0,h//t) if v==0 else (None,None) )):
                yield G
    else:
        t1,t2 = [x[2][0] for x in pieces]
        f1,f2 = [x[2][2] for x in pieces]
        M1,M2 = [sum(x[0]) for x in pieces]
        assert s==1 and h==t1*f1+t2*f2
        for n,l,z,r in arc(t1,t2,f1,f2,p,q,M1,M2):
            left,right = fan(l,z),fan(z,r)
            seq=left[:-1]+right
            G=Graph()
            for i,vec in enumerate(seq):
                mu=vec[0]
                sq=None if i in (0,len(seq)-1) else -det(seq[i-1],seq[i+1])
                order=min(f1*det(l,vec),f2*det(vec,r))
                G.vertex("C%d"%i,sq,mu,1+(p+q)*mu-order,i-1 if i else None)
            G.main(p,q,0,pieces[0])
            G.main(p,q,len(seq)-1,pieces[1])
            G.data=(n,l[1],r[1],z)
            if G.finish(p,q,h,m,m-2,seq.index(z),h//z[0]):
                yield G


def coarse(G):
    if G.minrank>G.maxrank:
        return "projection"
    if G.H==1:
        assert G.n>=2
        return "single"
    return "next"


def inspect():
    totals=Counter()
    for label,row,rec in cases():
        pieces,s,g0,K=rec
        k=len(pieces)
        if k>=3 or K:
            continue
        gg=list(graphs(row,rec))
        assert k!=1 or len(gg)==1
        print(label,k,"integral",len(gg))
        totals[k,"cases"]+=1
        totals[k,"all"]+=len(gg)
        totals[k,"kept cases"]+=any(coarse(G)=="next" for G in gg)
        for G in gg:
            reason=coarse(G)
            totals[k,reason]+=1
            print(" ",G.data,"n",G.n,"det",G.det,"proj",G.proj,
                  "rank",G.minrank,G.maxrank,"H",G.H,reason)
    print(sorted(totals.items()))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    inspect()
