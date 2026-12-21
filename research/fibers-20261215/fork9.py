"""G129. Automatic rational intersection test on the three-pronged resolution."""
from itertools import product
from functools import lru_cache
import sympy as sp


def table(lengths):
    # Center = 0. Branches are ordered outwards.
    size = 1+sum(lengths)
    M = sp.diag(-3, *([-2]*(size-1)))
    ends = []
    edges = []
    pos = 0
    for n, a in zip(lengths, [sp.Rational(1,6), sp.S.Half, sp.S.Half]):
        prev = 0
        for j in range(n):
            pos += 1
            M[prev, pos] = M[pos, prev] = 1
            edges.append((prev,pos))
            prev = pos
        M[pos,pos] = a-1
        ends.append(pos)
    return M, ends, edges


def run(lengths):
    M, ends, edges = table(lengths)
    assert (-1)**(M.rows-1)*M.det() > 0
    A = M.inv()
    size = M.rows
    target = sp.zeros(size,1)
    target[0] = 1
    for j,v in zip(ends,(1,2,2)):
        target[j] = v
    exc = [i for i in range(size) if i not in ends]
    coeff = {}
    # Each unit of contact adds one to J, so it suffices to partition six.
    inv = M.extract(exc,exc).inv()
    def possible(i, d):
        if d == 0:
            v = sp.Matrix([coeff.get(k,0) for k in range(size)])
            z = target - v
            k = inv*z.extract(exc,[0])
            if all(t.is_integer and t>0 for t in k) and M[:,exc]*k==z:
                w = sp.zeros(size,1)
                for j,t in zip(exc,k):
                    w[j] = t
                yield tuple(v), tuple(w)
            return
        for j in range(i, size):
            coeff[j] = coeff.get(j,0)+1
            yield from possible(j, d-1)
            coeff[j] -= 1

    @lru_cache(None)
    def proj(t):
        v = sp.Matrix(t)
        return (v.T*A*v)[0]
    def parts(v, k, lower=()):
        if not any(v):
            yield []
            return
        for t in product(*(range(i+1) for i in v)):
            if t < lower or not any(t):
                continue
            supp = tuple(j for j,x in enumerate(t) if x)
            if len(supp)>2 or (len(supp)==2 and supp not in edges):
                continue
            if len(supp)==1 and supp[0] in ends:
                continue
            cut = 3 if sum(t)==3 and max(k[j] for j in supp)<=2 else 2*sum(t)
            if max(k[i] for i in supp)>4:
                cut = 3*sum(t)
            if 2*proj(t) <= 6*sum(t)-cut-sum(x*y for x,y in zip(k,t)):
                continue
            for rest in parts(tuple(x-y for x,y in zip(v,t)),k,t):
                if len(supp)==2 and any(all(g[j]>0 for j in supp) for g in rest):
                    continue
                yield [t]+rest

    for v,k in possible(0,6):
        assert all(k[i]<=5 for i,u in enumerate(v) if u)
        for groups in parts(v,k):
            yield v,k,groups


def verify():
    for t, det in [((7,1,1), sp.Rational(1,168)), ((1,1,3), sp.Rational(1,72)),
                   ((1,2,2), 0), ((6,1,2), 0)]:
        M, ends, edges = table(t)
        E = [0]+ends
        J = [j for j in range(M.rows) if j not in E]
        assert (M.extract(E,E)-M.extract(E,J)*M.extract(J,J).inv()*M.extract(J,E)).det()==det
    found = []
    for a in range(1,7):
        for c in (1,2):
            if (a,c)==(6,2):
                continue
            for v,k,groups in run((a,1,c)):
                assert groups == [v]
                neighbors = (1,a+1,a+2)
                adjacent = [i for i in neighbors if v[i]]
                assert len(adjacent)<=1
                poles = sum(max(0,k[0]-k[i]) for i in neighbors)
                order = k[adjacent[0]]-k[0]+v[0] if adjacent else v[0]+1
                assert order > poles
                print("G129", (a,1,c), "contact", v, "coefficients", k,
                      "degree at most", poles, "local degree", order)
                found.append((a,c))
    assert found == [(2,1), (2,2), (3,1), (4,1), (5,1), (6,1)]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
