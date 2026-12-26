"""Independent exact rank test of (1942) before any modular projections."""
from flint import nmod_mat
from math import gcd,isqrt
from collections import Counter


def prime(n):
    return n>=2 and all(n % x for x in range(2,isqrt(n)+1))


def masks(d):
    done = set()
    for x in range(1, (1<<d)-1):
        if x in done:
            continue
        X = [(x>>i)&1 for i in range(d)]
        yield X
        for u in range(1,d):
            for a in range(d):
                done.add(sum(X[i]<<((u*i+a)%d) for i in range(d)))
    assert len(done) == (1<<d)-2


def field(h,P):
    # A completely split characteristic, larger than all the denominators' factors.
    M = (P+1)*h+1
    while not prime(M):
        M += h
    r = next(x for x in range(2,M) if pow(x,h,M)==1 and
             all(pow(x,i,M)!=1 for i in range(1,h) if h%i==0))
    return M,[pow(r,i,M) for i in range(h)]


def prepare(p,q,P,n,M,R):
    h=p*q
    w=[0]+[pow(u*(n+P*(h-u)),-1,M) for u in range(1,h)]
    units = [k for k in range(1,h) if gcd(k,h)==1]
    # c-hat(k(n-Pu)) times the u-th column of the matrix,
    # with a column for each possible nonzero location of d.
    def build(X,Y,indices):
        C = [(q*sum(R[(q*i*j)%h] for i in range(p) if X[i])*(j%q==0)
             -p*sum(R[(p*i*j)%h] for i in range(q) if Y[i])*(j%p==0))%M
             for j in range(h)]
        left = [[0]*h for k in units]
        for row,k in zip(left,units):
            for u in range(1,h):
                row[(k*P*u)%h] = w[u]*C[k*(n-P*u)%h] % M
        right = [[R[(v*i)%h] for i in indices] for v in range(h)]
        return (nmod_mat(left,M)*nmod_mat(right,M)).tolist()
    return build


def test(p,q,P):
    h=p*q
    M,R=field(h,P)
    n=max(((-a*pow(P,-1,q))%q,a) for a in range(p,q+1,p))[1]
    rows = [1,q,n]
    builds = [prepare(p,q,P,j,M,R) for j in rows]
    c = Counter()
    for X in masks(p):
        for Y in masks(q):
            I=[(x*q+y*p)%h for x in range(p) for y in range(q) if X[x]==Y[y]]
            assert len(set(I)) == len(I)
            mat=[[1]*len(I)]
            for j,f in enumerate(builds):
                mat.extend(f(X,Y,I))
                if nmod_mat(mat,M).rank() == len(I):
                    c[j]+=1
                    break
            else:
                c[3]+=1
    assert c[0] == (224 if q==11 else 576) and sum(c.values())==c[0]
    print(p,q,P,M,rows,[c[i] for i in range(4)],flush=True)


if __name__ == "__main__":
    for P in (13,73,79,83,101,151):
        test(7,11,P)
    test(7,13,97)
