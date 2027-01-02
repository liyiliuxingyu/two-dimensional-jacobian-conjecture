"""Integral tree and vertical intersection checks for G7208--7227, no geometry assumed."""
from itertools import product
from math import gcd

def components(vertices, edges):
    neigh = {v:[] for v in vertices}
    for a,b in edges:
        neigh[a].append(b)
        neigh[b].append(a)
    unseen = set(neigh)
    out = []
    while unseen:
        s = unseen.pop()
        touched, work = {s},[s]
        while work:
            t = work.pop()
            for q in neigh[t]:
                if q in unseen:
                    unseen.remove(q)
                    touched.add(q)
                    work.append(q)
        out.append(touched)
    return out

def cycles(m, adj):
    h = gcd(m,*adj)
    edges = [(a,(a+j)%m) for j in adj for a in range(m)]
    assert len(components(range(m),edges)) == h
    z = 0
    for j in adj:
        n = len(components(range(m),[(a,(a+j)%m) for a in range(m)]))
        assert n == gcd(m,j)
        z += m-n
    q2 = 2*h-2*m+z
    assert q2>=0 and q2%(2*h)==0
    assert (q2>0)==(sum(j%m!=0 for j in adj)>=3)
    return q2//2,h

def check(tree,w):
    nodes = list(range(len(w)))
    neigh = [[j if a==i else a for a,j in tree if i in (a,j)] for i in nodes]
    if gcd(*w)>1 or any(sum(w[j] for j in neigh[i])%w[i] for i in nodes):
        return None
    genus,h = zip(*(cycles(w[i],[w[j] for j in neigh[i]]) for i in nodes))
    g = {(i,j):gcd(w[i],w[j]) for i,j in tree}
    ve = [(i,a) for i in nodes for a in range(h[i])]
    ed = [((i,a%h[i]),(j,a%h[j])) for i,j in tree for a in range(g[i,j])]
    assert len(components(ve,ed))==1
    betti = 1+len(ed)-len(ve)
    delta = sum(genus)+betti
    assert 2*delta-2==sum((len(neigh[i])-2)*w[i] for i in nodes)
    for i in nodes:
        m = w[i]
        sub = components([x for x in nodes if x!=i],[e for e in tree if i not in e])
        num = bad = total = 0
        for S in sub:
            v = next(t for t in neigh[i] if t in S)
            b = gcd(m,*(w[t] for t in S))
            r = len(components([a for a in ve if a[0] in S],
                               [(a,z) for a,z in ed if a[0] in S and z[0] in S]))
            assert b==r
            num += gcd(m,w[v])-b
            total += m+gcd(m,w[v])-2*b
            bad += b!=m
        local = 1-h[i]+num
        assert 0<=local<=betti and 2*(local+genus[i])==2-2*m+total<=2*delta
        if delta==0:
            assert bad<=2 and (h[i]<m or bad<=1)
    return delta

def trees():
    seen = {}
    shapes = [(1,[])]
    for n in range(2,7):
        shapes += [(n,[(i,i+1) for i in range(n-1)]),
                   (n,[(0,i) for i in range(1,n)])]
    shapes.append((6,[(0,1),(0,2),(0,3),(1,4),(1,5)]))
    used = set()
    for n,T in shapes:
        for w in product(range(1,7),repeat=n):
            a = (tuple(T),w)
            if a in used:
                continue
            d = check(T,w)
            if d is not None:
                used.add(a)
                seen[d] = seen.get(d,0)+1
    print("distinct labeled weighted samples by delta =",sorted(seen.items()))
    print("total trees =",len(used))
    assert 0 in seen and 1 in seen and max(seen)>=2

def blow(A,n,I):
    k=len(n)
    z=[int(i in I) for i in range(k)]
    B=[[A[i][j]-z[i]*z[j] for j in range(k)]+[z[i]] for i in range(k)]
    B.append(z+[-1])
    return B,n+[sum(n[i] for i in I)]

def matrix_test():
    total = matches = 0
    configs = [(), ((0,),), ((0,),(0,1)), ((0,),(0,1),(1,2)),
               ((0,),(0,1),(2,),(0,2))]
    for config in configs:
        A,n=[[0]],[1]
        for I in config:
            assert len(I)==1 or A[I[0]][I[1]]==1
            A,n=blow(A,n,I)
        for b in range(2,9):
            for x in product(range(b),repeat=len(n)):
                ok = all(sum(a*t for a,t in zip(row,x))%b==0 for row in A)
                assert ok==all((u-x[0]*v)%b==0 for u,v in zip(x,n))
                total += 1
                matches += ok
    print("vertical kernel vectors tested =",total,"in kernels =",matches)

if __name__ == "__main__":
    trees()
    matrix_test()
    print("PASS - finite tree arithmetic and matrix checks only")
