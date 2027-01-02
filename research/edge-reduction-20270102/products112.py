"""Independent GF(37) polynomial identity check. Standard library only.

All eight indeterminates are kept. Exponents are encoded in radix 64. Every
intermediate monomial has weight <= 32, verified before each certificate product.
The solver instead set x8 = 1 and used logarithmic derivatives and low tails.
"""
from functools import lru_cache
from itertools import permutations
from hashlib import sha256
from pathlib import Path
from collections import Counter

P=37
x=[64**i for i in range(8)]
one={0:1}

def exponents(m):
    assert 0<=m<64**8
    return [(m//a)%64 for a in x]

def weight(m):
    return sum(i*j for i,j in enumerate(exponents(m),1))

def check(f,d):
    assert 0<=d<=32
    for m,c in f.items():
        assert 1<=c<P and weight(m)==d

def reduce(f):
    return {m:c%P for m,c in f.items() if c%P}

def scale(f,c):
    return reduce({m:c*a for m,a in f.items()})

def add(pairs):
    h={}
    for c,f in pairs:
        for m,a in f.items():h[m]=h.get(m,0)+c*a
    return reduce(h)

def mul(a,b):
    if not a or not b:return {}
    # Uniform input weights follow inductively in the series operations.
    assert weight(next(iter(a)))+weight(next(iter(b)))<=32
    h={}
    for i,u in a.items():
        for j,v in b.items():h[i+j]=h.get(i+j,0)+u*v
    return reduce(h)

def prod(f,g):
    return [add((1,mul(f[j],g[i-j])) for j in range(i+1)) for i in range(19)]

def inputs():
    g=[one]+[{x[i]:1} for i in range(8)]+[{}]*10
    # Solve w^3 = g, at index i the omitted linear term is 3 w_i.
    w=[one]
    for i in range(1,19):
        old=add((1,mul(mul(w[j],w[k]),w[i-j-k]))
                for j in range(i) for k in range(min(i,i+1-j)) if i-j-k<i)
        w.append(scale(add([(1,g[i]),(-1,old)]),pow(3,-1,P)))
        check(w[-1],i)
    assert prod(prod(w,w),w)==g
    f=prod(w,g)
    theta=prod(w,f)
    assert prod(prod(f,f),f)==prod(prod(g,g),prod(g,g))
    # Laurent coefficients in q. The operator below uses the HIGH truncation
    # instead of the low tail used by the search.
    h={3-i:w[i] for i in range(19)}
    H={15-i:theta[i] for i in range(13)}
    assert min(H)==3
    rows=[[{} for j in range(6)] for i in range(6)]
    def term(e,j,a,z):
        if -2<=e<=3:rows[3-e][j]=add([(1,rows[3-e][j]),(a,z)])
    eps=pow(8,-1,P)
    kap=3*eps
    for m,z in h.items():
        term(m,0,3*eps**2*m,z)
        term(m,0,kap**2*m*(m-1)//2,z)
        term(m-1,1,-2*eps*m,z)
        term(m-1,1,-kap*m*(m-1),z)
        term(m-2,2,m*(m-1)//2,z)
        term(m-1,3,m,z)
        term(m,4,2*pow(5,-1,P)-m,z)
        for j,y in H.items():
            if -2<=m+j-2<=3:
                term(m+j-2,5,j*pow(5,-1,P)-m,mul(z,y))
    for i,row in enumerate(rows):
        for j,extra in enumerate([0,-1,-2,-1,0,13]):
            if row[j]:check(row[j],i+extra)
    # Enumerate all 720 products, sorting factors only to keep the zeros cheap.
    terms=[]
    for perm in permutations(range(6)):
        q=one
        for a in sorted([rows[i][j] for i,j in enumerate(perm)],key=len):
            q=mul(q,a)
            if not q:break
        parity=sum(j>y for i,j in enumerate(perm) for y in perm[i+1:])%2
        terms.append(((-1)**parity,q))
    det=add(terms)
    check(det,24)
    return f[12:19]+[det]

@lru_cache(None)
def monomials(d):
    # Increasing tuple (e8,e7,...,e1), computed with explicit weights.
    out=[]
    def visit(i,remaining,m):
        if i==1:
            out.append(m+remaining)
            return
        for j in range(remaining//i+1):
            visit(i-1,remaining-i*j,m+x[i-1]*j)
    visit(8,d,0)
    assert all(weight(m)==d for m in out) and len(out)==len(set(out))
    return out

def verify(path):
    code="0123456789abcdefghijklmnopqrstuvwxyz_"
    polys=inputs()
    weights=[12,13,14,15,16,17,18,24]
    for q,d in zip(polys,weights):
        check(q,d)
        assert q
    print("input weights",*weights)
    print("input supports",*map(len,polys))
    data=path.read_text(encoding="ascii")
    print("table",sha256(data.encode()).hexdigest())
    count=0
    steps=Counter()
    blocks=0
    dependencies=[]
    expo=[0]*8
    refined=[0]*8
    for i,line in enumerate(data.splitlines(),8):
        fields=line.split("\t")
        row,d,e=map(int,fields[:3])
        assert i==row==len(polys) and 0<=e<d<=32 and (d-e)%8==0
        assert len(fields)%2==1
        r={}
        prev=-1
        parents=set()
        deficit=0
        for j in range(3,len(fields),2):
            a=int(fields[j])
            coeffs=fields[j+1]
            assert prev<a<i and weights[a]<=d
            parents.add(a)
            prev=a
            v=monomials(d-weights[a])
            assert len(coeffs)==len(v) and coeffs.strip("0")
            blocks+=1
            # Homogeneous degrees total d. Individual exponents sum to <=32,
            # hence no digit carry. Integer sums have no intermediate rounding.
            for y,c in zip(v,coeffs):
                if c=="0":continue
                z=code.index(c)
                count+=1
                deficit=max(deficit,refined[a]-exponents(y)[7])
                for m,b in polys[a].items():
                    r[m+y]=r.get(m+y,0)+z*b
        r=reduce(r)
        check(r,d)
        assert r
        steps[d]+=1
        s=(d-e)//8
        assert all(exponents(m)[7]>=s for m in r)
        t={m-s*x[7]:c for m,c in r.items()}
        check(t,e)
        polys.append(t)
        weights.append(e)
        dependencies.append(parents)
        expo.append(s+max(expo[a] for a in parents))
        refined.append(s+deficit)
        if i==8 or e==0:print("row",i,"weight",d,"drop to",e,"support",len(t))
    assert len(polys)==242 and polys[-1]==one and weights[-1]==0
    used={241}
    for i in reversed(range(8,len(polys))):
        if i in used:used.update(dependencies[i-8])
    assert used==set(range(len(polys)))
    print("rows by product weight",sorted(steps.items()))
    print("steps",len(dependencies),"multiplier blocks",blocks,"nonzero terms",count)
    assert count==184165
    print('powers of x8 in the original ideal',expo[-1],refined[-1])
    print("PASS - final polynomial 1, dividing only by powers of x8")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    verify(Path(__file__).with_name("multipliers37.tsv"))
