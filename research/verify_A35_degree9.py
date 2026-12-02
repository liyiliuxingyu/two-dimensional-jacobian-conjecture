"""Direct nine-letter check using only the six displayed four-meridian relations."""
from collections import defaultdict
from itertools import permutations

N = 9
identity = bytes(range(N))
padding = bytes(range(N,256))
def compose(p,q):
    return q.translate(p+padding)

def inv(p):
    return bytes(p.index(i) for i in range(N))

def braid3(p,q):
    pq,qp = compose(p,q),compose(q,p)
    return compose(pq,p) == compose(qp,q)

def braid5(p,q):
    pq,qp = compose(p,q),compose(q,p)
    return compose(compose(pq,pq),p) == compose(compose(qp,qp),q)

def conjugate(x,y):
    return compose(inv(y),compose(x,y))

def kind(p):
    seen = set()
    lengths = []
    for i in range(N):
        if i in seen:
            continue
        j, n = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            n += 1
        lengths.append(n)
    return tuple(sorted(lengths))

def main():
    classes = defaultdict(list)
    for perm in permutations(range(N)):
        if any(i == x for i,x in enumerate(perm)):
            classes[kind(perm)].append(bytes(perm))
    for key, cls in sorted(classes.items()):
        b = cls[0]
        ds = [d for d in cls if compose(d,b) == compose(b,d)]
        triples = extensions = 0
        for c in cls:
            if c == b or not braid3(b,c):
                continue
            u = conjugate(b,c)
            good = [d for d in ds if braid5(d,u)]
            triples += len(good)
            if not good:
                continue
            aa = [a for a in cls if compose(a,c) == compose(c,a)]
            for d in good:
                v = conjugate(u,d)
                extensions += sum(braid3(a,d) and compose(a,v) == compose(v,a) for a in aa)
        print(key, len(cls), triples, extensions,flush=True)
        assert extensions == 0
if __name__ == '__main__':
    main()
