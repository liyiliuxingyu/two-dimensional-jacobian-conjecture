"""Path gluing, rotations and leading coefficients. Use only exact arithmetic."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def primitive(M, D):
    w = M[1:]+(1,)
    R = tuple(1+m*d for m,d in zip(M,D,strict=True))
    P = tuple(1+a*d for a,d in zip(w,D,strict=True))
    Q = [prod(P[:i])*prod(R[i+1:]) for i in range(len(M))]
    C = gcd(*Q)
    H = tuple(q//C for q in Q)
    N = tuple(x*y for x,y in zip(R,H))+(P[-1]*H[-1],)
    return w,R,P,C,H,N


def match(weights):
    # gcds of nonzero minors by a recurrence on terminal edges
    h = len(weights)//2+1
    a = b = [1]+[0]*(h-1)
    for y in weights:
        a,b = b,[1]+[gcd(b[i],y*a[i-1]) for i in range(1,h)]
    return tuple(v//u for u,v in zip(b,b[1:]))


def smith(mat):
    if not mat:
        return ()
    mat = smith_normal_form(Matrix(mat), domain=ZZ)
    return tuple(abs(int(t)) for t in mat.diagonal())


def independent(M,w,R,P,H,N):
    # Original columns including the old diagonal relations, then the bidiagonal matrix.
    h = len(M)
    raw,small = [],[]
    for i in range(h-1):
        row = [0]*h
        row[i:i+2] = P[i],-R[i+1]
        small.append(row[:])
        row[i] *= M[i]//w[i]
        extra = [0]*(h-1)
        extra[i] = N[i+1]
        raw.append(row+extra)
    return smith(raw),smith(small)


def bezout(seq):
    rem,vals = seq[0],[1]
    for n in seq[1:]:
        a,b = rem,n
        x,y = 1,0
        while b:
            a,b,x,y = b,a%b,y,x-a//b*y
        vals = [t*x for t in vals]+[(a-rem*x)//n]
        rem = a
    assert sum(k*x for k,x in zip(vals,seq)) == rem == 1
    return vals


def phase_test(M,D,expected):
    # Enumerate ratios with U1=1 as rational turns. Also solve compatibility
    # of the sets of possible L_i without selecting a global root.
    w,R,P,C,H,N = primitive(M,D)
    n = N[0]
    u = tuple(h*d for h,d in zip(H,D))
    bez = bezout((n,)+u)
    count = Counter()
    def visit(i,U,A):
        if i == len(M):
            L = -sum(p*a for p,a in zip(bez[1:],A))%1
            key = ((-n*L)%1,)+tuple((a+r*L)%1 for a,r in zip(A,u))
            count[key] += 1
            if not any(key) or count[key]==1:
                # Intersect the possible roots at all levels.
                v = F(0)
                possible = None
                for j,alpha in enumerate(A):
                    base = (v+M[j]*alpha)%1
                    roots = {(base+k)/H[j] for k in range(H[j])}
                    z = base/H[j]
                    assert (u[j]*z+alpha)%1 == (N[j]*z-v)%1 == 0
                    v = (v+(M[j]-w[j])*alpha)%1
                    assert (N[j+1]*z-v)%1 == 0
                    possible = roots if possible is None else possible.intersection(roots)
                assert possible == (set() if any(key) else {L})
            return
        for z in range(R[i]):
            a = ((z-D[i]*U)/R[i])%1
            assert (R[i]*a+D[i]*U)%1 == 0
            visit(i+1,(U+(M[i]-w[i])*a)%1,A+(a,))
    visit(0,F(0),())
    assert len(count)==C and set(count.values())=={n}
    assert independent(M,w,R,P,H,N)==(expected,expected)
    print("phase",M,D,"N",N,"H",H,"SNF",expected,"roots",sum(count.values()),"classes",C)


def check(M,k,J,full=False):
    D = tuple(J*d for d in k)
    w,R,P,C,H,N = primitive(M,D)
    t,n,E = M[0],N[0],N[-1]
    h = len(M)
    if gcd(n,t)>1:
        return None
    assert prod(R) == n*C and prod(P[:-1]) == C*H[-1]
    assert all(gcd(x,m*J)==1 for x,m in zip(H,M))
    assert all(gcd(d,m)==a for d,m,a in zip(k,M,w))
    u = tuple(x*d for x,d in zip(H,D))
    assert gcd(n,*u)==1
    assert all(N[i+1] == H[i]*P[i] for i in range(h))
    assert all(H[i]-H[i+1]==w[i]*(u[i+1]-u[i])>0 for i in range(h-1))
    if h>=2:
        assert n >= (1+w[0]*J)*(1+t*w[0]*J) >= 27 and E >= 8
        assert 3*n >= (2*t+1)*(E+1)
    A = pow(H[0],-1,J*t)
    z = tuple((x*A-1)//(m*J) for x,m in zip(H,M))
    assert all(x*A-1==m*J*r for x,m,r in zip(H,M,z))
    for i in range(h-1):
        assert M[i]//w[i]*P[i]*z[i] == k[i+1]-k[i]+R[i+1]*z[i+1]
    b = -pow(J*t*t,-1,n)
    pure = k[0]+R[0]*z[0]
    assert pure*J*t == n*A-1 and (t*b-pure)%n==0
    assert (C==1)==all(gcd(P[i],R[j])==1 for i,j in combinations(range(h),2))
    weights = tuple(v for pair in zip(P,R[1:]) for v in pair)
    factors = match(weights)
    assert prod(factors)==C
    assert all(y%x==0 for x,y in zip(factors,factors[1:]))
    if full:
        assert independent(M,w,R,P,H,N)==(factors,factors)
    return C,factors


def main():
    for M,D,snf in [((2,),(1,),()),((4,2),(2,3),(1,)),((4,2),(2,7),(5,)),
                    ((8,4,2),(4,6,25),(1,17))]:
        phase_test(M,D,snf)
    M,k = (27,9,3),(9,15,17)
    assert check(M,k,1,True)==(4,(2,2))
    print("noncyclic",M,k,primitive(M,k)[4],"SNF",(2,2))
    for M in ((2,),(3,),(4,2),(6,3),(8,4,2),(12,6,3),(18,9,3),(27,9,3),
              (16,8,4,2),(24,12,6,3),(36,18,9,3),(32,16,8,4,2)):
        counts = Counter()
        w = M[1:]+(1,)
        def walk(i,data):
            if i<len(M):
                for d in range(data[-1]+1 if data else 1,49):
                    if gcd(d,M[i])==w[i]:
                        walk(i+1,data+(d,))
                return
            for J in (1,2,3,5,7):
                full = counts["tests"]%61==0
                ans = check(M,data,J,full)
                if ans is None:
                    counts["rejected"]+=1
                    continue
                C,factors = ans
                counts["tests"]+=1
                counts["smith"]+=full
                counts["unique"]+=C==1
                counts["noncyclic"]+=len(factors)>1 and factors[-2]!=1
        walk(0,())
        print("M",M,*(f"{x}={counts[x]}" for x in ("tests","smith","rejected","unique","noncyclic")))
    print("Integer models only. No Keller realization is claimed.")


if __name__ == "__main__":
    main()
