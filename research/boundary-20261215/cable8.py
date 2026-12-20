"""Two-level fixed braids from A37, generated directly. Python + SymPy."""
from sympy import ZZ, Matrix
from sympy.matrices.normalforms import smith_normal_form
from collections import Counter

if not __debug__:
    raise RuntimeError('Enable assertions')


def cycle(n,*words):
    p=list(range(n))
    for w in words:
        for i,j in zip(w,w[1:]+w[:1]):
            p[i]=j
    return tuple(p)


def mul(p,q):
    return tuple(p[j] for j in q)


def power(p,k):
    if k<0:
        inv=[0]*len(p)
        for i,j in enumerate(p):inv[j]=i
        return power(inv,-k)
    z=tuple(range(len(p)))
    while k:
        if k%2:z=mul(z,p)
        p=mul(p,p)
        k//=2
    return z


def representatives(j):
    m,n=2*j+1,3*j+1
    N=3*m
    C=cycle(N, list(range(n)),list(range(n,2*n)))
    P=power(C,-pow(3,-1,n))
    # W=(0,m,n,n+b,N-1) labels the two cuts and the singleton.
    for typ in (1,2):
        b=m if typ==1 else m-1
        a,A,c,B,s=0,m,n,n+b,N-1
        # The first segment is length m. Its endpoint A returns to a, so D(A)=a.
        partial=cycle(N,[a,A],[c,B])
        compressed=(cycle(N,[A,B,s]) if typ==1 else cycle(N,[c,s],[A,B]))
        D=mul(compressed,partial)
        V=mul(D,C)
        assert power(V,m)==power(C,0)
        assert power(D,5)==power(C,0)
        for r in range(5):
            tau=power(D,r)[a]
            edges=[]
            for i in range(m):
                t=power(C,i)
                for _ in range(4):
                    edges.append((t[tau],t[D[tau]]))
                    tau=D[tau]
                tau=D[tau]
            q=power(P,0)
            for x in edges:q=mul(q,cycle(N,x))
            assert q==P
            yield typ,r,edges


def boundary(j,T):
    m,n=2*j+1,3*j+1
    N=3*m
    g=3-4*m-4*n
    size=2*len(T)
    def lift(x,w):
        out=[0]*size
        for a in w:
            e=abs(a)-1
            if x not in T[e]:continue
            k=T[e].index(x)
            out[2*e+(k if a>0 else 1-k)] += 1 if a>0 else -1
            x=T[e][1-k]
        return x,out
    def wrap(word,k):
        return word*k if k>=0 else [-u for u in word[::-1]]*(-k)
    path,meridian=[],[]
    for i in range(m):
        a,b=divmod(i+n,m)
        U=wrap(list(range(1,4*m+1)),-a)
        for t in range(4):
            if b:
                path.append(U)
                meridian.append(4*b+t)
            else:
                c,d=divmod(t+g,4)
                path.append(U+wrap([1,2,3,4],-c))
                meridian.append(d)
    forest=list(range(N))
    rel=[]
    for i,(a,b) in enumerate(T):
        for x in (a,b):
            w=path[i]
            h,u=lift(x,[i+1]+w)
            k,v=lift(x,w+[meridian[i]+1])
            assert h==k
            rel.append([a-b for a,b in zip(u,v)])
        if forest[a]!=forest[b]:
            row=[0]*size
            row[2*i]=1
            rel.append(row)
            forest=[x if x!=forest[b] else forest[a] for x in forest]
    assert len(set(forest))==1
    W=[]
    i=0
    for _ in range(4*m):
        W+=path[i]
        i=meridian[i]
    assert i==0
    exp=sum(1 if a>0 else -1 for a in W)
    assert exp==-((4*m-4)*4*n+4*(3-4*m))
    q,z=lift(T[0][0],[1,1])
    r,x=lift(T[0][0],W+[1,1])
    assert q==r==T[0][0]
    def invs(M):
        v=smith_normal_form(Matrix(M),domain=ZZ).diagonal()
        return tuple(abs(int(t)) for t in v if abs(t)!=1)
    return invs(rel),invs(rel+[z]),invs(rel+[x])


if __name__=='__main__':
    for j in range(1,5):
        counts=Counter((typ,boundary(j,T)) for typ,_,T in representatives(j))
        assert counts==Counter({(typ,((0,), (3,), ())):5 for typ in (1,2)})
        print("G78 j",j,"exterior, branched filling, framing filling",counts,flush=True)
    for j in range(1,201):
        m,n=2*j+1,3*j+1
        p=3-4*m
        q=p-4*n
        b=4*(q+4*m*n)
        gamma=(4*m-4)*4*n+3*p
        assert q==-5*(4*j+1) and 4*n+3*(q//5)==1
        assert gamma-4*m+1==b-2
    print("G78 slope and winding formulas checked through j=200")
