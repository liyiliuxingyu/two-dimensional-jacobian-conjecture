"""Check equations (1813), (1910), and the exceptional projection before descent."""
from flint import fmpz_poly as Poly
from functools import lru_cache
from math import lcm
from sympy import cyclotomic_poly, Symbol
from itertools import product
from random import Random
X=Symbol("X")

@lru_cache(maxsize=None)
def phi(D):
    return Poly([int(x) for x in cyclotomic_poly(D,X,polys=True).all_coeffs()[::-1]])

def f(D,indices):
    a=[0]*D
    for i in indices:
        a[i%D]+=1
    return Poly(a)%phi(D)

def numerator(D,E,n,M):
    @lru_cache(maxsize=None)
    def S(j):
        return f(D,(j*i for i in E))
    total=Poly([])
    for j in range(1,D):
        total+=S(j)*S((n-j)%D)*(M//j)
    return total%phi(D)

def row(P,g,A,B,n):
    assert 0<n<g and len(A)==len(B)
    D=P*g
    M=lcm(*range(1,D))
    direct=numerator(D,A,n,M)-numerator(D,B,n,M)
    d=[int(i in A)-int(i in B) for i in range(D)]
    assert d==d[:P]*g
    assert sum(d)==0
    predicted=Poly([])
    for u in range(1,P):
        du=f(D,(i*u*g for i in range(P) if d[i]==1))-f(D,(i*u*g for i in range(P) if d[i]==-1))
        assert du
        b=D+n-g*u
        S=f(D,(i*b for i in A))
        predicted+=du*S*(M//(g*u)+M//b)*g
    assert direct==predicted%phi(D)
    return bool(direct)

rng=Random(1910)
# Coprime quotient. At least one derivative must separate the subsets.
for P,g in [(7,11),(11,7),(7,11*13)]:
    D=P*g
    checks=[]
    for _ in range(3):
        C={i for i in range(D) if i%P>=2 and rng.randrange(2)}
        A=C|set(range(0,D,P))
        B=C|set(range(1,D,P))
        if len(A)%g==0:
            A.remove(min(C))
            B.remove(min(C))
        found=[n for n in range(1,g) if g%n==0 and row(P,g,A,B,n)]
        assert found
        checks.append(found)
    print("period, coprime complementary order, nonzero rows:",P,g,checks)

# Repeated prime. x means the exponent of a primitive P^2 root, and y of an R root.
P,R=7,11
D=P*P*R
g=P*R
def system(mode):
    if mode==0:
        C={i for i in range(D) if i%P>=2 and rng.randrange(2)}
    elif mode==1:
        C={i for i in range(D) if i%P==2 and i%R<3 or i%(P*P)==3}
    else:
        C={i for i in range(D) if i%P==2 and i%R<3}
    return C|set(range(0,D,P)), C|set(range(1,D,P))
for mode in range(3):
    A,B=system(mode)
    f1=f(D,A)
    fR=f(D,(i*R for i in A))
    assert (bool(f1),bool(fR))==[(True,True),(False,True),(False,False)][mode]
    if mode==0:
        assert row(P,g,A,B,1)
    elif mode==1:
        assert row(P,g,A,B,R)
    else:
        M=lcm(*range(1,D))
        for E in [A,B]:
            K={i%g for i in E}
            assert len(K)*P==len(E)
            # Substitute t^P to put the smaller cyclotomic field in the original one.
            small=numerator(g,K,1,M)
            z=Poly([0]*P+[1])
            assert numerator(D,E,P,M)==(P*small(z))%phi(D)
        assert row(P,g,A,B,P)
    print("repeated period, mode, cardinality, S_1 and S_R nonzero:",P,mode,len(A),bool(f1),bool(fR))

# All zero-one 3x4 matrices of additive rank (mixed differences zero).
count=0
for E in product((0,1),repeat=12):
    b=lambda i,j:E[4*i+j]
    if all(b(i,j)+b(0,0)==b(i,0)+b(0,j) for i in range(3) for j in range(4)):
        assert (all(b(i,j)==b(i,0) for i in range(3) for j in range(4)) or
                all(b(i,j)==b(0,j) for i in range(3) for j in range(4)))
        count+=1
assert count==2**3+2**4-2
print("binary matrices with all mixed differences zero:",count)
