"""G6757 and G6761. Block enumeration adapted from orbits99.py."""
from collections import deque
from math import factorial
from sympy.combinatorics import Permutation, PermutationGroup

def block_lattice(gens, degree):
    # Exhaust all invariant equivalences by closing star pairs at letter zero.
    # Transitivity makes the class of zero determine the whole equivalence.
    def closure(b):
        parent = list(range(degree))
        def root(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        todo = [(0,i) for i in b]
        while todo:
            i,j = todo.pop()
            x,y = root(i),root(j)
            if x == y:
                continue
            parent[x] = y
            todo.extend((g[i],g[j]) for g in gens)
        return frozenset(i for i in range(degree) if root(i)==root(0))
    start = frozenset({0})
    queue, found = deque([start]), {start}
    while queue:
        b = queue.popleft()
        for i in range(1,degree):
            if i not in b:
                c = closure(b|{i})
                if c not in found:
                    found.add(c)
                    queue.append(c)
    return found


def check_group(gens, size, order, expected):
    gp=PermutationGroup([Permutation(g) for g in gens])
    observed=int(gp.order())
    assert gp.is_transitive() and observed==order,(observed,order)
    blocks=block_lattice(gens,size)
    assert blocks==expected, (blocks,expected)
    # The point stabilizer's fixed letters give the centralizer size.
    st=gp.stabilizer(0)
    return len([j for j in range(size) if st.orbit(j)=={j}])

def inside(d):
    return {frozenset(range(0,d,k)) for k in range(1,d+1) if d%k==0}

def varying(a,m,d,principal):
    n=a*(m-1)+1
    gens=[]
    for j in range(a):
        # Critical circles on a star, each lifted with total shift -1.
        c=[0]+list(range(j*(m-1)+1,(j+1)*(m-1)+1))
        p=dict(zip(c,c[1:]+c[:1]))
        gens.append([p.get(i,i)*d+(k-int(i==0))%d for i in range(n) for k in range(d)])
    delta=1 if principal else -a
    gens.append([i*d+(k+delta)%d for i in range(n) for k in range(d)])
    parity=d%2==0 and m%2==0 and (not principal or n%2==0)
    expected=inside(d)|{frozenset(range(n*d))}
    order=factorial(n)*d**n//(2 if m%2 or parity else 1)
    assert check_group(gens,n*d,order,expected)==d
    return order

def fixed(a,d):
    gens=[[((i+1)%a)*d+k for i in range(a) for k in range(d)],
          [i*d+(k+int(i==0))%d for i in range(a) for k in range(d)]]
    expected=inside(d)|{frozenset(i*d+k for i in range(0,a,t) for k in range(d))
                         for t in range(1,a+1) if a%t==0}
    assert check_group(gens,a*d,a*d**a,expected)==d

total=0
for a in range(2,6):
    for m in range(2,6):
        if a*(m-1)+1>10:
            continue
        for d in range(1,5):
            result=[varying(a,m,d,p) for p in [True,False]]
            if (a,m,d) in [(2,2,2),(3,2,2),(2,4,4),(4,3,3)]:
                print("a m d",a,m,d,"principal and integral orders",*result)
            total+=2
print("Varying vertex: order, blocks and centralizer",total)
for a in range(2,9):
    for d in range(2,6):
        fixed(a,d)
print("Fixed vertex: order, blocks and centralizer",28)
