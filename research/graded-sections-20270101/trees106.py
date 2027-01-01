"""G7148--7165: exact local compatibility and labeled blowup trees."""
from fractions import Fraction as Q
from math import gcd
from itertools import product

rows = slots = marks = 0
for A,N,Z in product(range(5,32),range(1,15),range(1,12)):
    for s in range(1,17):
        if (A*N-1)%s or gcd(s,Z)!=1:
            continue
        rows += 1
        r=3
        b=(A*N-1)//s
        f=gcd(N,Z)
        old=Q(r*s+A*Z,r*s)
        new=old-Q(Z,r*s*N)
        L=N*r+b*Z
        assert new==Q(L,N*r) and gcd(N,L)==f
        assert (new*r).denominator==N//f
        assert r*N*(N-1)*(old-new)==Q((N-1)*Z,s)
        for n in range(1,Z+1):
            allowed=[j for j in range(N+1) if Z*j<n*N and (n-A*Z*j)%s==0]
            other=sorted((n*N-s*h)//Z for h in range(1,n*N//s+1) if (n*N-s*h)%Z==0)
            assert allowed==other
            slots += len(allowed)
        # Move along the positive Bezout solutions until strictly between the radii.
        n0,l0=N//f,L//f
        h0=0 if n0==1 else (-pow(l0,-1,n0))%n0
        for step in (1,4,9):
            h=h0+(step+s+1)*n0
            a=(l0*h+1)//n0
            assert gcd(a,h)==1 and N*a-L*h==f
            assert new<Q(a,r*h)<old
            marks += 1
print("Straightened profiles",rows,"removable positions", slots, "primitive marks", marks)

def grow(weights,edges):
    # Smooth point on a single component, or crossing of two components.
    idx=len(weights)
    for i,m in enumerate(weights):
        yield weights+(m,),edges+((i,idx),)
    for loc,(a,b) in enumerate(edges):
        yield weights+(weights[a]+weights[b],),edges[:loc]+edges[loc+1:]+((a,idx),(b,idx))

def branches(weights,edges):
    graph=[[] for _ in weights]
    for a,b in edges:
        graph[a].append(b)
        graph[b].append(a)
    assert len(edges)==len(weights)-1
    tall=0
    for cut,weight in enumerate(weights):
        bad=0
        visited={cut}
        for root in graph[cut]:
            stack=[root]
            divides=True
            while stack:
                v=stack.pop()
                assert v not in visited
                visited.add(v)
                divides &= weights[v]%weight==0
                stack.extend(u for u in graph[v] if u not in visited)
            bad += int(not divides)
        assert len(visited)==len(weights) and bad<=2
        tall += int(weight>1 and len(graph[cut])>=3)
    return tall

def traverse(left, weights=(1,), edges=()):
    if left==0:
        return 1,branches(weights,edges)
    count=tall=0
    for w,e in grow(weights,edges):
        n,m=traverse(left-1,w,e)
        count+=n
        tall+=m
    return count,tall

n,tall=traverse(6)
assert n==1*3*5*7*9*11
print("Six-step blowup histories",n,"branch vertices of multiplicity > 1",tall)
assert list(grow((1,1),((0,1),)))[-1][0]==(1,1,2)
print("A two-end path need not have unit weight throughout.")
print("These checks omit surface resolution and geometric realizability.")
