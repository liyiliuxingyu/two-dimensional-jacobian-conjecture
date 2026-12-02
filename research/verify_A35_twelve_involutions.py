"""Independent last-stage check by matchings and centralizer orbits (Python 3)."""
from functools import lru_cache
from pathlib import Path
import sys

I = bytes(range(12))
@lru_cache(maxsize=120000)
def table(p):
    return p + bytes(range(12,256))

def mul(p,q):
    return q.translate(table(p))

def conj(p,g):  # g an involution
    return mul(g,mul(p,g))

def matches(left,k,p):
    if not k:
        yield bytes(p)
        return
    if len(left)<2*k:
        return
    i,*tail=left
    yield from matches(tail,k,p)
    for j in tail:
        p[i],p[j]=j,i
        yield from matches([x for x in tail if x!=j],k-1,p)
        p[i],p[j]=i,j

def alternating(p,q,k):
    # For involutions the length-k braid is equivalent to (pq)^k = 1.
    z=mul(p,q)
    value=I
    for _ in range(k):
        value=mul(value,z)
    return value==I

def sym(swaps):
    p=bytearray(I)
    for i,j in swaps:
        p[i],p[j]=p[j],p[i]
    return bytes(p)

R13=(-6,-5,-4,-2,4,-6,-5,-4,2,4,5,6,-4,2,4,5)
R14=(-6,-5,-4,-2,4,5,6,-5,-6,-5,-4,2,4,5,6,5)

def holds(word,images):
    v=I
    for letter in word:
        v=mul(v,images[abs(letter)])
    return v==I

def solve(k):
    cls=list(matches(list(I),k,bytearray(I)))
    b=sym([(2*j,2*j+1) for j in range(k)])
    gens=[sym([(2*j,2*j+1)]) for j in range(k)]
    gens.extend(sym([(2*j,2*j+2),(2*j+1,2*j+3)]) for j in range(k-1))
    if k==5:
        gens.append(sym([(10,11)]))
    ds=[d for d in cls if mul(d,b)==mul(b,d)]
    pending={c for c in cls if c!=b and alternating(b,c,3)}
    quads=fives=0
    while pending:
        c=next(iter(pending))
        orbit={c}
        todo=[c]
        while todo:
            x=todo.pop()
            for g in gens:
                y=conj(x,g)
                if y not in orbit:
                    orbit.add(y)
                    todo.append(y)
        assert orbit<=pending
        pending-=orbit
        u=conj(b,c)
        aa=[a for a in cls if mul(a,c)==mul(c,a)]
        for d in ds:
            if not alternating(d,u,5):
                continue
            v=conj(u,d)
            for a in aa:
                if mul(a,v)!=mul(v,a) or not alternating(a,d,3):
                    continue
                quads+=len(orbit)
                for e in ds:
                    if mul(e,a)!=mul(a,e):
                        continue
                    images={1:a,2:b,4:c,5:d,6:e}
                    if holds(R13,images) and holds(R14,images):
                        fives+=len(orbit)
    print(k,len(cls),quads,fives,flush=True)
    assert (quads,fives)==({5:3840,6:69120}[k],0)

if __name__=='__main__':
    if len(sys.argv)>1:
        root=Path(sys.argv[1]).resolve()
        sys.path.insert(0,str(root))
        from finite_35_quotients.verify_s6 import signed_relations
        from hashlib import sha256
        raw=root/'finite_a35/exact-3_5.json'
        assert sha256(raw.read_bytes()).hexdigest()=='8b753a448f45f52e4b93a7c663076ed58dcfbde06cc4e469502398d335341258'
        words,_=signed_relations(raw,9)
        assert (words[12],words[13])==(R13,R14)
    for k in (5,6):
        solve(k)
