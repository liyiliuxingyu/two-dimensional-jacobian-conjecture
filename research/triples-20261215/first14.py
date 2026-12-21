"""Q201. Boundary Gram tests for row 1, before any claimed realization."""
from itertools import combinations, product
from math import isqrt
from pathlib import Path
import sys
from sympy import Matrix, eye
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"seven-20261215"))
from fifth10 import prev, details


def parts(mu,k,key=()):
    if k == 0:
        if not any(mu):
            yield ()
    elif k <= sum(mu):
        for w in product(*(range(x+1) for x in mu)):
            if w < key or not any(w):
                continue
            for sub in parts([x-y for x,y in zip(mu,w)],k-1,w):
                yield (w,)+sub


def profiles(a,n):
    N = 9+n
    mat = -2*eye(N)
    def link(i,j):
        mat[i,j] = mat[j,i] = 1
    for i in range(n):
        link(i,i+1)
    i = n+1
    for t,arms in zip((0,n),((1,2),(1,2,2)) if a==1 else ((1,1,2),(2,2))):
        for length in arms:
            link(t,i)
            if length == 2:
                link(i,i+1)
            i += length
    # The four omitted components in order A,Q,B,C.
    A,Q,B,C = n+4 if a==4 else n+3,n+2 if a==4 else n+4,n+6,n+8
    out = [A,Q,B,C]
    H = Matrix([2]*(n+1)+[int(i not in out) for i in range(n+1,N)])
    V = [1,2,1,1]
    assert mat*H == Matrix([V[out.index(i)] if i in out else 0 for i in range(N)])
    det = abs(mat.det())
    assert det == 108-3*a*(6-a)*n
    R = mat.inv().extract(out,out)
    for b in range(1,7-n):
        k = n+b-1
        surv = []
        for p in parts(V,k):
            W = Matrix(p)
            G = -eye(k)-W*R*W.T
            if G.rank()>b or not (-G).is_positive_semidefinite:
                continue
            invalid = False
            for t in combinations(range(k),b):
                disc = abs(det*G.extract(t,t).det())
                if isqrt(disc)**2 != disc:
                    invalid = True
                    break
            if invalid:
                continue
            # No genus bounds for n=3,4 were used.
            assert n < 3
            if b>4:
                continue
            m = [sum(x*y for x,y in zip(row,(2,3,2,2)))-1 for row in p]
            assert min(m)>=1
            t = (a*(6-a)*n-8)//2
            if (k-4)%2 == 0:
                s = (k-4)//2
                assert 16-t-3*s > b-1
                if b<=3:
                    I = 20-k-t
                    for dm in product(*(range(-u,u+1,2) for u in m)):
                        if sum(dm):
                            continue
                        G2 = G.row_join(Matrix(dm))
                        G2 = G2.col_join(Matrix([list(dm)+[2*s-2*I]]))
                        assert G2.rank() > b or not (-G2).is_positive_semidefinite
            delta = 19-k-t
            assert delta == 24-b-n-a*(6-a)*n//2
            if n==2:
                assert all(sum(row[j] for j in (0,2,3))<=1 for row in p)
                pole = tuple(sum(row[j]*u for row,u in zip(p,m)) for j in (0,2,3))
                if a==1:
                    assert pole == (4 if b==3 else 1,1,1)
                    assert delta >= 13 and delta > (6-1)*(2-1)
                else:
                    assert b==3 and pole[0]==1 and sorted(pole[1:])==[1,4]
                    assert delta == 11 and delta > (3-1)*(6-1)
            surv.append(p)
        if surv:
            print("a, n, b, profiles",a,n,b,len(surv))
            yield b,len(surv)


def run():
    row = sorted(prev.coarse(5))[0]
    assert row[:4] == (3,2,6,6)
    raw = [(tuple(p[2][2] for p in z),tuple(sum(p[0]) for p in z))
           for z,s,g,K in details(5,row) if len(z)==2 and K==0]
    assert sorted(raw) == [((1,5),(1,5)),((4,2),(4,2))]
    for n in (1,5):
        assert (45-7*n)//2 > 4
    for a,n,expected in [(1,2,[(3,1),(4,1)]),(1,3,[]),(1,4,[]),
                         (4,1,[(2,3),(3,6),(4,2)]),(4,2,[(3,2)])]:
        assert list(profiles(a,n)) == expected
    print("Q201 arithmetic checks passed")


if __name__ == "__main__":
    run()
