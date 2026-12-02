"""Independent finite-field test of the four-involution obstruction (Python 3)."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

def finite_test(p):
    def normalize(m):
        k = next(x for x in m if x % p)
        inv = pow(k, -1, p)
        return tuple(x*inv % p for x in m)

    @lru_cache(None)
    def mul(m,n):
        a,b,c,d = m
        e,f,g,h = n
        return normalize((a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))

    def alternating(x,y,k):
        left = right = (1,0,0,1)
        for i in range(k):
            left = mul(left, x if i%2==0 else y)
            right = mul(right, y if i%2==0 else x)
        return left == right

    # Enumerate all nonsingular projective trace-zero matrices, independently
    # of any coordinates or trace equations used in the proof.
    invs = sorted({normalize((a,b,c,-a)) for a,b,c in product(range(p),repeat=3)
                   if (a*a+b*c)%p})
    # At odd p each determinant square class gives a single conjugacy class:
    # rescale to equal determinants, then use the common rational canonical form.
    reps = {}
    for b in invs:
        determinant = (b[0]*b[3]-b[1]*b[2])%p
        reps.setdefault(pow(determinant,(p-1)//2,p),b)
    triples = extensions = 0
    for b in reps.values():
        ds = [d for d in invs if mul(b,d)==mul(d,b)]
        for c in invs:
            if b==c or not alternating(b,c,3):
                continue
            u = mul(c,mul(b,c))
            for d in ds:
                if not alternating(d,u,5):
                    continue
                triples += 1
                v = mul(d,mul(u,d))
                for a in invs:
                    if mul(a,c)==mul(c,a) and mul(a,v)==mul(v,a) and alternating(a,d,3):
                        extensions += 1
    assert extensions==0
    print(p,len(invs),len(reps),triples,extensions)
    mul.cache_clear()

def check_words(root):
    from hashlib import sha256
    sys.path.insert(0,str(root.resolve()))
    from finite_35_quotients.verify_s6 import signed_relations, relator, inverse
    raw = root / "finite_a35/exact-3_5.json"
    assert sha256(raw.read_bytes()).hexdigest()=="8b753a448f45f52e4b93a7c663076ed58dcfbde06cc4e469502398d335341258"
    words,_ = signed_relations(raw,9)
    u = (-4,2,4)
    v = (-5,)+u+(5,)
    for x,y,k in [((2,),(4,),3),((2,),(5,),2),((5,),u,5),
                  ((1,),(4,),2),((1,),(5,),3),((1,),v,2)]:
        left = (x+y)*(k//2)+(x if k%2 else ())
        right = (y+x)*(k//2)+(y if k%2 else ())
        assert relator(inverse(left)+right) in words

if __name__=="__main__":
    if len(sys.argv)>1:
        check_words(Path(sys.argv[1]))
    print("p involutions b_classes triples extensions")
    for prime in [3,5,7,11,19,31]:
        finite_test(prime)
