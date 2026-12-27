"""Graph periods and actual permutation orders, independently computed."""
from math import factorial, gcd, lcm, prod
from sympy.combinatorics import Permutation, PermutationGroup


def edges(c):
    return zip(c, c[1:]+c[:1])


def lifts(n, cycles, sizes, shifts):
    res = []
    for C,w in zip(cycles,shifts,strict=True):
        assert len(set(C)) == len(C)
        A = []
        for k,d in enumerate(sizes):
            base = len(A)
            perm = dict(edges(C))
            for i in range(n):
                jump = w.get(i,(0,)*len(sizes))[k]
                assert i in C or jump == 0
                A.extend(base+d*perm.get(i,i)+(x+jump)%d for x in range(d))
        res.append(Permutation(A))
    return res


def add(x,y,d):
    return tuple((a+b)%m for a,b,m in zip(x,y,d,strict=True))


def negative(x):
    return tuple(-a for a in x)


def period_group(n,cycles,d,shifts):
    zero = (0,)*len(d)
    adj = [[] for _ in range(n)]
    for C,w in zip(cycles,shifts,strict=True):
        for i,j in edges(C):
            a = w.get(i,zero)
            adj[i].append((j,a))
            adj[j].append((i,negative(a)))
    tree = {0:zero}
    frontier = [0]
    gens = set()
    while frontier:
        i = frontier.pop()
        for j,a in adj[i]:
            b = add(tree[i],a,d)
            if j in tree:
                gens.add(add(b,negative(tree[j]),d))
            else:
                frontier.append(j)
                tree[j] = b
    assert len(tree) == n
    group = {zero}
    for v in gens:
        old = group.copy()
        for x in old:
            y = x
            while True:
                y = add(y,v,d)
                if y == x:
                    break
                group.add(y)
    return group


def boundary(gens):
    return prod(reversed(gens),start=Permutation(list(range(gens[0].size))))


def counter():
    cycles = [[0,1,2,3,4],[2,3,4,5,6],[6,7,8,9,10],[10,11,12,13,14]]
    for flag in range(2):
        d = (3,3)
        shifts = [{c[-1]:(1,1)} for c in cycles]
        if flag:
            shifts[0].update({2:(1,0),3:(-1,0)})
        W = period_group(15,cycles,d,shifts)
        gs = lifts(15,cycles,d,shifts)
        assert all(p.cycle_structure=={15:2,1:60} for p in gs)
        assert boundary(gs).cycle_structure=={45:2}
        assert len(W)==3**(1+flag)
        order = int(PermutationGroup(gs).order())
        assert order == factorial(15)//2 * len(W)**14 * 3
        print("abstract n=15, changed",flag,"period",len(W),"order",order,flush=True)


def nested(c):
    # n=12*c+3, E=3*c+2; root map has two (1+2*c)-cycles,
    # each lifted to a cycle of length 3*(1+2*c) over the three labels.
    assert c%4==2
    r = 1+2*c
    n = 3*(2*r-1)
    E = 3*c+2
    C = [[0]+list(range(1,r)),[0]+list(range(r,2*r-1))]
    cycles = []
    shift = []
    for support in C:
        nxt = dict(edges(support))
        i,z = 0,0
        A = []
        h = {}
        for _ in range(3*r):
            current = i*3+z
            A.append(current)
            v,z = divmod(z+2*(i==support[-1]),3)
            h[current] = v
            i = nxt[i]
        assert (i,z)==(0,0) and len(set(A))==3*r and sum(h.values())==2
        a,b = A[:E],A[E-1:]
        assert len(a)==len(b)==E
        f = {i:h[i] for i in a[:-1]}
        f[a[-1]] = 1-sum(f.values())
        g = {i:h[i] for i in b}
        g[b[-1]] -= f[a[-1]]
        assert sum(f.values())==sum(g.values())==1
        cycles.extend((a,b))
        shift.extend((f,g))
    return n,E,cycles,shift


def compare():
    checks = 0
    for c in (2,6,10,14):
        n,E,C,V = nested(c)
        for d in [(1,1),(1,3,9),(3,3),(3,5,15),(3,9,15),(5,7)]:
            origin = [tuple((i*i+3*i*k+k)%m for k,m in enumerate(d)) for i in range(n)]
            shifts = [{i:tuple(v[i]+x-y for x,y in zip(origin[j],origin[i]))
                       for i,j in edges(a)} for a,v in zip(C,V)]
            G = lifts(n,C,d,shifts)
            assert sorted(len(z) for z in boundary(G).cyclic_form)==sorted(n*m for m in d)
            for g in G:
                assert sorted(len(z) for z in g.cyclic_form)==sorted(E*m for m in d)
            for a,b in ((0,1),(2,3)):
                assert sorted(len(z) for z in (G[b]*G[a]).cyclic_form)==sorted((2*E-1)*m for m in d)
            W = period_group(n,C,d,shifts)
            assert W=={tuple(a%m for m in d) for a in range(lcm(*d))}
            for j,m in enumerate(d):
                L = lcm(*(d[:j]+d[j+1:]))
                alone = {w for w in W if all(k==j or not u for k,u in enumerate(w))}
                assert len(alone) == m//gcd(m,L)
            checks += 1
            if c==2 and d==(3,3):
                order = int(PermutationGroup(G).order())
                assert order == factorial(n)*3**n
                print("nested n=27 coincident order",order)
    print("nested arithmetic permutation models",checks)


if __name__=="__main__":
    counter()
    compare()
    print("No realization by a Keller map is assumed.")
