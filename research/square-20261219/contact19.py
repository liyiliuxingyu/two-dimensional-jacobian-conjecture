"""Independent small checks of G309 and the contact path bound."""
from fractions import Fraction as Q
from itertools import combinations, product
from functools import lru_cache
import sympy as s

if not __debug__:
    raise RuntimeError("Assertions required")


@lru_cache(None)
def trees(n):
    # Every unordered binary contact tree on up to n roots, allowing fat leaves.
    out = [(n,)]
    for k in range(1, n//2+1):
        for a, b in product(trees(k), trees(n-k)):
            if k < n-k or a <= b:
                out.append((n,a,b))
    return tuple(out)


def matrix(tree, avg, depth):
    n=tree[0]
    if len(tree)==1:
        return [[avg]*n for _ in range(n)],[n]
    # Pick a positive rational step and enforce full row sums n*avg.
    step=Q(1,2**depth)
    h=avg+step
    M=[[h]*n for _ in range(n)]
    offset=0
    groups=[]
    for child in tree[1:]:
        m=child[0]
        C,L=matrix(child,h-Q(n*step,m),depth+1)
        groups.extend(L)
        for i,row in enumerate(C):
            M[offset+i][offset:offset+m]=row
        offset+=m
    assert offset==n
    return M,groups


def check():
    eq=strict=0
    for n in range(2,10):
        for tr in trees(n):
            # Homothetic translation of exponents includes negative contacts.
            avg=Q(3-n,n)
            M,groups=matrix(tr,avg,0)
            assert all(sum(row)==n*avg for row in M)
            assert all(M[i][i]<=M[i][j] for i in range(n) for j in range(n))
            assert all(M[i][j]<=max(M[i][k],M[j][k])
                       for i,j,k in product(range(n),repeat=3))
            for d in range(1,n):
                best=max(min(sum(M[i][j] for j in I if i!=j) for i in I)
                         for I in combinations(range(n),d+1))
                if all((m*d)%n==0 for m in groups):
                    assert best==d*avg
                    eq+=1
                else:
                    assert best>d*avg
                    strict+=1
    print("G309 exact optima n<=9, equality/strict",eq,strict)



def greedy():
    count=0
    for n in range(2,9):
        for tr in trees(n):
            M,_=matrix(tr,Q(3-n,n),0)
            for v in [[0]*n,[Q(((j+1)*5)%7-3,3) for j in range(n)]]:
                J=[]
                total=0
                for k in range(1,n+1):
                    b,i=max((sum(M[i][j] for j in J)-v[i],i)
                           for i in range(n) if i not in J)
                    def score(I):
                        return min(sum(M[i][j] for j in I if i!=j)-v[i] for i in I)
                    # The product over J has poles at most v on all remaining indices.
                    assert all(sum(M[h][j] for j in J)-b<=v[h] for h in range(n) if h not in J)
                    J.append(i)
                    assert score(J)==b==max(map(score,combinations(range(n),k)))
                    total+=b
                    count+=1
                assert total==sum(M[i][j] for i in range(n) for j in range(i))-sum(v)
    print("G310 greedy vs exhaustive, two pole assignments n<=8",count)


def limits():
    x,y,z,w=s.symbols("x y z w")
    count=0
    for sizes,frac in [([2,4],Q(1,2)),([3,3],Q(2,3)),([2,2,2],Q(1,2)),
                       ([4,4],Q(1,4)),([2,4,2],Q(1,2))]:
        n=sum(sizes)
        q=2
        gap=12
        rho=[-gap//m for m in sizes]
        # x tends to infinity, the centers are distinct constants.
        centers=[0,3,-2][:len(sizes)]
        P=s.prod(s.prod((y-c)*x**(-r)-j for j in range(1,m*q+1))
                 for c,r,m in zip(centers,rho,sizes))
        # P has leading coefficient x^(q*gap*h). Normalize so E=0 on each disc.
        t=len(sizes)
        power=x**(gap*(1-t))
        P=s.Poly(P*power**q,y)
        assert P.LC()==x**(gap*q)
        def root(V):
            # Polynomial part at infinity from direct triangular coefficient comparison.
            V=s.Poly(V,y)
            a=s.sqrtdenest(s.sqrt(V.LC()))
            N=V.degree()//2
            coeff=[a]
            for j in range(1,N+1):
                coeff.append(s.cancel((V.nth(2*N-j)-sum(coeff[i]*coeff[j-i]
                                             for i in range(1,j)))/(2*a)))
            return sum(c*y**(N-j) for j,c in enumerate(coeff))
        # Avoid symbolic choice of sqrt(x^(2g)) by working with a monic polynomial.
        W=s.expand(root(P.as_expr()/x**(2*gap))*x**gap)
        d=int(n*frac)
        F=x**int(gap*frac)*s.prod((y-c)**int(m*frac)
                                  for c,m in zip(centers,sizes))
        def reduced(A,c,r):
            f=s.expand(A.subs(y,c+x**r*z))
            assert all(i.as_powers_dict().get(x,0)<=0 for i in s.Add.make_args(f))
            return f.coeff(x,0)
        for m,c,r in zip(sizes,centers,rho):
            a=s.prod((c-b)**j for b,j in zip(centers,sizes) if b!=c)
            v=reduced(P.as_expr(),c,r)
            u=reduced(W,c,r)
            g=reduced(F,c,r)
            assert s.expand(u-a*root(v.subs(z,y)/a**2).subs(y,z))==0
            k=int(m*frac)
            assert s.rem(g,u-w,z)==g and s.degree(g,z)==k
            assert g.coeff(z,k)**frac.denominator==a**frac.numerator
            count+=1
    print("G309 local polynomial parts and leading coefficients",count)


if __name__=="__main__":
    check()
    limits()
    greedy()
