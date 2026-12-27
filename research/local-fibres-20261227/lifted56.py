"""G2952--54. Signed shift arithmetic, then images of the kernel.
The kernel is computed by following each edge of the projection's Cayley graph.
A Hermite normal form computes its size in (Z/d)^n without enumerating d^n.
"""
from math import gcd
from sympy import Matrix, eye, symbols
from sympy.matrices.normalforms import hermite_normal_form

def generators(s,D,w):
    n = 2*s-2
    def cyc(c):
        return tuple(c[(c.index(x)+1)%len(c)] if x in c else x for x in range(n))
    sig = cyc(list(range(s)))
    tau = cyc([1,0]+list(range(s,n)))
    g = (sig,tuple(D if i==s-1 else 0 for i in range(n)))
    h = (tau,tuple(w if i==1 else (D-w if i==n-1 else 0) for i in range(n)))
    return g,h

def mul(g,h):
    p,v = g
    q,u = h
    return (tuple(p[j] for j in q),tuple(u[i]+v[j] for i,j in enumerate(q)))

def one(n):
    return tuple(range(n)),(0,)*n

D,w = symbols("D w")
for s,word,expected in [
   (3,"gghggh",(2*D-w,D+w,D+w,2*D-w)),
   (4,"gghghgghgh",(2*D-w,D+2*w,D+2*w,2*D-w,2*D-w,2*D-w)),
   (4,"gghgghhghh",(2*D,2*D,D+w,2*D-w,2*D-w,D+w))]:
    g,h = generators(s,D,w)
    a = unit = one(2*s-2)
    for c in word:
        a = mul(a, g if c=="g" else h)
    assert a[0]==unit[0]
    assert all((u-v).expand()==0 for u,v in zip(a[1],expected))
    print("word",s,word,a[1])

def relations(s,D,w):
    g,h = generators(s,D,w)
    a = one(2*s-2)
    reps = {a[0]:a}
    queue = [a]
    rel = set()
    for b in queue:
        for u in (g,h):
            c = mul(u,b)
            if c[0] not in reps:
                queue.append(c)
                reps[c[0]] = c
            else:
                r = reps[c[0]]
                # Inverse(r) after c, shifts indexed by starting positions.
                rel.add(tuple(i-j for i,j in zip(c[1],r[1])))
    assert len(reps)=={3:12,4:120}[s]
    return sorted(rel)

for s in (3,4):
    n = 2*s-2
    runs = extra = 0
    for dx in range(1,13):
        for Dee in range(-2,5):
            for phase in (-3,-2,0,1,3):
                if gcd(Dee,phase,dx)!=1:
                    continue
                rel = relations(s,Dee,phase)
                a = gcd(dx,2,Dee) if s==3 else 1
                b = gcd(dx,Dee*(3 if s==3 else 2))
                for v in rel:
                    assert sum(v)%b==0 and all((i-v[0])%a==0 for i in v)
                # Equal residues mod a, then sum mod b in the resulting lattice.
                H = hermite_normal_form(Matrix(rel).T.row_join(dx*eye(n)))
                assert H.det()==(a**(n-1))*b//gcd(a,b,n)
                runs += 1
                extra += (a>1)
    print("kernel projections",n,"cases",runs,"extra parity cases",extra)
