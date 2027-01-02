"""G69-71. Compress the group before assigning any permutations.
Only Python integer operations. No previous braid or Smith program imported.
"""
from collections import Counter
from functools import cache
from itertools import permutations
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Assertions required")

# G64 inputs: E, n, and u_i including the initial and final values.
rows = (
    (1,6,(9,2)), (1,6,(9,4)), (1,8,(12,3)), (1,8,(12,2,5)),
    (2,6,(8,9)), (2,6,(8,11)), (2,6,(9,4)), (2,6,(9,5)),
    (2,6,(10,13)), (2,6,(15,8)), (2,8,(12,3)), (2,8,(12,5)),
    (2,8,(12,6,9)), (2,8,(12,6,11)), (2,8,(12,10,13)),
    (2,10,(15,4)), (2,12,(18,4,13)), (2,12,(18,3,8)),
)

def generate(E):
    # Reconstruct all possible gcd chains from (64); check their actual bounds.
    B = 4+12*E
    def descend(w, cost):
        for v in range(E+1, B+3-cost):
            e = gcd(v,w)
            if e == w:
                continue
            more = cost + (w//e-1)*v
            if more>B+2:
                continue
            if e>1:
                for tail in descend(e,more):
                    yield (v,)+tail
            else:
                h = more-w*v
                if (more>=2+2*E and 6<=w*v<=B and h!=1
                        and w*v-12*E<=2*h<=4):
                    assert more%2==0
                    yield (v,)
    for q in range(2,15):
        for k in range(2,9):
            for j in range(k+1,10):
                if gcd(k,j)!=1 or k*q<5:
                    continue
                cost=1+q*(k*j-k-j)
                if cost>15:
                    continue
                for tail in descend(q,cost):
                    yield E,k*q,(q*j,)+tail

def geometry(n, us):
    series = []
    w, total, previous = n, 0, 0
    ps = []
    for u in us:
        assert total % w == 0
        p = u - total//w
        if ps and p >= previous:
            return None
        e = gcd(w,u)
        assert e == gcd(w,p) < w
        k, j = w//e, (p-previous)//e
        series.append((k,j))
        ps.append(p)
        total += (w-e)*p
        previous = p
        w = e
    assert w == 1 and total % 2 != n % 2
    return tuple(ps), tuple(series), (total+1-n)//2, 1-n-ps[-1]

def power(word,n):
    if n < 0:
        return tuple(-i for i in reversed(word)) * (-n)
    return word*n

def presentation(series):
    # Relations grouped by greatest generator occurring.
    # Return levels of relations and the last B as a word.
    B = ()
    rels = [[]]
    for i,(k,j) in enumerate(series,1):
        P, R = (i,), (i+1,)
        a = pow(j,-1,k)
        b = (1-a*j)//k
        A = power(B,-a) + power(P,-b)
        B = power(B,k) + power(P,-j)
        rels.append([power(R + A,k) + power(B,a)])
        if a != 1:
            rels[-1].append(R + B + power(R,-1) + power(B,-1))
    return rels, B

def configure(degree):
    global vertices, group, swaps
    vertices = tuple(range(degree))
    group = tuple(permutations(vertices))
    swaps = tuple(p for p in group if sum(i != v for i,v in enumerate(p)) == 2)

configure(5)

@cache
def inverse(p):
    return tuple(p.index(i) for i in vertices)

@cache
def change(p,h):
    return tuple(h[p[inverse(h)[j]]] for j in vertices)

def connected(reps):
    s = {0}
    for _ in vertices:
        s |= {p[i] for i in s for p in reps}
    return len(s) == len(vertices)

def identity(reps,rel):
    val = vertices
    for i in rel:
        g = reps[i-1] if i>0 else inverse(reps[-1-i])
        val = tuple(val[a] for a in g)
    return val == vertices

def find(rels, reps=(), stabilizer=group):
    i = len(reps)
    if i == len(rels):
        if connected(reps):
            assert len(stabilizer) == 1
            yield reps
        return
    pool = swaps if i+1 == len(rels) else group
    for g in pool:
        if any(change(g,h) < g for h in stabilizer):
            continue
        new = reps + (g,)
        if not all(identity(new,r) for r in rels[i]):
            continue
        small = tuple(h for h in stabilizer if change(g,h)==g)
        yield from find(rels,new,small)

def lift(reps, rels, B, h):
    # Positive letters act through inverse permutations.
    # Contract a spanning tree. Kill the ordinary lifted meridians.
    m = len(reps)
    comp = list(vertices)
    edge = {}
    for a,p in enumerate(reps,1):
        for u in vertices:
            v = inverse(p)[u]
            if comp[u]!=comp[v]:
                comp = [comp[u] if c==comp[v] else c for c in comp]
            elif a != m or u != v:
                edge[a,u] = len(edge)
    assert len(set(comp)) == 1 and len(edge)==len(vertices)*(m-2)+3

    def chain(v, w):
        start = v
        row = [0]*len(edge)
        for i in w:
            a = abs(i)
            if i<0:
                v = reps[a-1][v]
            if (a,v) in edge:
                row[edge[a,v]] += 1 if i>0 else -1
            if i>0:
                v = inverse(reps[a-1])[v]
        assert v == start
        return row

    mat = [chain(v,w) for level in rels for w in level for v in vertices]
    start = min(v for v in vertices if reps[-1][v]!=v)
    return edge, mat, chain(start,(m,m)), chain(start,B + power((m,),-h))

def pivots(mat):
    # Integer row operations only. No column is skipped in a full-rank run.
    M = [r[:] for r in mat]
    out = []
    for i in range(len(M[0])):
        k = len(out)
        if k==len(M):
            break
        for j in range(k+1,len(M)):
            while M[j][i]:
                q = M[k][i] // M[j][i]
                M[k],M[j] = M[j],[a-q*b for a,b in zip(M[k],M[j])]
        if M[k][i]:
            out.append(abs(M[k][i]))
    return out

def order(mat):
    diag = pivots(mat)
    assert len(diag)==len(mat[0])
    return prod(diag)

def example():
    series = ((2,3),(4,-19))
    rels, B = presentation(series)
    P = (1,2,3,4,0)
    R = (3,4,0,1,2)
    T = (3,1,2,0,4)
    reps = (P,R,T)
    assert all(identity(reps,w) for L in rels for w in L)
    edge,M,z,x = lift(reps,rels,B,0)
    print('example (12,-7)',edge)
    print(*M,z,x,sep='\n')
    w = (8,4,4,-4,-4,4,5,-4)
    def val(row):
        return sum(u*v for u,v in zip(row,w))
    assert not any(map(val,M))
    assert val(z)==1 and val(x)==-4
    assert order(M[:7]+[z])==1
    print('orders:',order(M+[z]),order(M+[x]))

def test():
    example()
    assert sorted(rows)==sorted([*generate(1),*generate(2)])
    valid=0
    count=Counter()
    for E,n,us in rows:
        info=geometry(n,us)
        if not info:
            print('invalid',E,n,us)
            continue
        valid+=1
        ps,series,delta,h = info
        rels,B=presentation(series)
        weights=[n]
        for k,j in series:
            weights.append(weights[-1]//k)
        def winding(word):
            return sum((1 if i>0 else -1)*weights[abs(i)-1] for i in word)
        assert winding(B)-h == -2*delta
        assert all(winding(w)==0 for level in rels for w in level)
        orbits=Counter()
        for reps in find(rels):
            edge,M,z,x=lift(reps,rels,B,h)
            assert len(pivots(M)) == len(edge)-1
            a,b = order(M+[z]),order(M+[x])
            orbits[a,b]+=1
            count[E,a,b]+=1
        print(E,n,ps,delta,h,dict(orbits))
    assert valid==15 and count=={(1,1,5):3,(2,1,5):3,(2,1,4):1,(2,3,3):9,(2,3,15):1}
    print('G69-71: 15 valid rows,',sum(count.values()),'orbits. Both orders checked.')

if __name__ == '__main__':
    test()
