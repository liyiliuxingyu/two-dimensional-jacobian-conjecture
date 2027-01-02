"""Exact permutation checks for the interpolating polynomial and cyclic lifts."""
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

def check(m,a,t):
    n = 2*m-1
    h, d = t*a, t*a*n
    A = [*range(m)]
    B = [0,*range(m,n)]
    def move(c):
        p = {u:v for u,v in zip(c,c[1:]+c[:1])}
        return [p.get(i,i)*h+j for i in range(n) for j in range(h)]
    def shift(c,k):
        return [i*h+((j+k)%h if i in c else j) for i in range(n) for j in range(h)]
    gens = [move(A),move(B),shift(A,-t),shift(range(n),1)]
    group = PermutationGroup([Permutation(g) for g in gens])
    H = factorial(n)//(2 if m%2 else 1)
    order = int(group.order())
    assert group.is_transitive() and order == t*(a**n)*H
    expected = {frozenset(range(0,h,b)) for b in range(1,h+1) if h%b==0}
    expected.add(frozenset(range(0,d,t)))
    expected.add(frozenset(range(d)))
    observed = block_lattice(gens,d)
    assert observed == expected, (m,a,t,observed,expected)
    return order,sorted(map(len,observed))

count = 0
for m in range(2,7):
    for a in (1,2,3,4,6):
        for t in ((1,2) if m%2==0 else (1,)):
            order,sizes = check(m,a,t)
            if (m,a) in ((2,1),(3,3),(4,4),(6,6)):
                print(f"m={m} a={a} signs={t} order={order} blocks={sizes}")
            count += 1
print(f"{count} lifted groups: orders and complete block lists checked")
