"""Independent finite checks of the boundary counts in G2903--G2919."""
from collections import Counter
from itertools import product
from math import gcd, lcm

def divs(n):
    return [a for a in range(1,n+1) if n%a==0]

def connected(a, phi, beta, p):
    base = [-1]*(p*(a+sum(beta)))
    def root(x):
        while base[x]!=-1:
            x = base[x]
        return x
    first = p*a
    edges = []
    for f,b in zip(phi,beta):
        for j in range(p*f):
            x,y = j%(p*a),first+j%(p*b)
            edges.append((x,y))
            i,k = root(x),root(y)
            if i!=k:
                base[k] = i
        first += p*b
    counts = Counter(root(j) for j in range(len(base)))
    e = Counter(root(x) for x,y in edges)
    d = gcd(a,*beta)
    z = d-a+sum(f-b for f,b in zip(phi,beta))
    assert len(counts)==p*d
    assert z%d==0 and z>=0
    assert all(e[w]-counts[w]+1==z//d for w in counts)
    criterion = all(f==max(a,b) and max(a,b)%min(a,b)==0
                    for f,b in zip(phi,beta)) and sum(b<a for b in beta)<=1
    assert (z==0)==criterion
    return z==0

graphs = forests = 0
for B in range(2,17):
    # Two finite directions. The last end is the one at infinity.
    for v in product(range(1,B+1),repeat=2):
        alpha = gcd(B,*v)
        phi = [gcd(B,x) for x in (*v,sum(v))]
        twice = 2*alpha+B-sum(phi)
        assert twice>=0 and twice%(2*alpha)==0
        for beta in product(*(divs(f) for f in phi)):
            graphs += 1
            forests += connected(alpha,phi,beta,3)
print("G2903-04 graphs",graphs,"forests",forests)

pairs = collars = 0
for phi in range(1,81):
    for beta,b in product(divs(phi),repeat=2):
        p = 3
        circles = Counter((j%(p*beta),j%(p*b)) for j in range(p*phi))
        g = gcd(beta,b)
        assert len(circles)==p*lcm(beta,b)
        assert all((x-y)%(p*g)==0 and count==phi//lcm(beta,b)
                   for (x,y),count in circles.items())
        pairs += 1
        for short in divs(b):
            # Fix a target fine phase and take its own truncation.
            f = p*b-1
            early = Counter(j%(p*beta) for j in range(f%(p*short),p*phi,p*short))
            late = Counter(j%(p*beta) for j in range(f,p*phi,p*b))
            assert sum(early.values())-sum(late.values())==phi//short-phi//b
            for s in range(p*beta):
                a = int((s-f)%(p*gcd(short,beta))==0)*phi//lcm(beta,short)
                z = int((s-f)%(p*g)==0)*phi//lcm(beta,b)
                assert early[s]-late[s]==a-z>=0
            collars += 1
print("G2906,G2919 pairs",pairs,"collars",collars)

n = 0
for d,k in product(range(1,26),repeat=2):
    for beta in divs(d*k):
        q = beta//gcd(beta,k)
        moved = Counter((3*j*k+1)%(3*beta) for j in range(d))
        assert d%q==0 and len(moved)==q and set(moved.values())=={d//q}
        n += 1
print("G2913 marked phase triples",n)
