"""Exact homogeneous elimination, evaluation and trace tests for G1395-1397."""
import sympy as sp
from flint import fmpq, fmpq_mat
from functools import lru_cache
vars4 = sp.symbols('x2:6')
h=[1,1,*vars4]
d=[1]
for n in range(1,13):
    d.append(sp.expand(sum((1+5*j-2*n)*h[j]*d[n-j]
                    for j in range(1,min(n,5)+1))/sp.Integer(2*n-1)))
rels=[sp.Poly(x,*vars4,domain=sp.QQ).clear_denoms(convert=True)[1].as_dict() for x in d[9:]]
def wt(k):
    return sum(a*b for a,b in zip(k,range(2,6)))

@lru_cache(None)
def mons(n,l=5):
    if l==1:
        return [()] if n==0 else []
    return [m+(i,) for i in range(n//l+1) for m in mons(n-l*i,l-1)]

def rows(n):
    for k,r in enumerate(rels,9):
        for m in mons(n-k):
            yield {tuple(a+b for a,b in zip(m,s)):int(v) for s,v in r.items()}


def matrix_model(limit=33):
    forms={}
    basis=[]
    for n in range(limit+1):
        ms=mons(n)
        if not ms:
            continue
        index={m:i for i,m in enumerate(ms)}
        left=len(ms)
        A=fmpq_mat(len(list(rows(n))),left+len(basis))
        for i,r in enumerate(rows(n)):
            for m,v in r.items():
                if m in index:
                    A[i,index[m]]=v
                else:
                    for j,b in forms[m].items():
                        A[i,left+j]+=v*b
        # The first block specializes H_1=0 by taking top weights.
        if n>=29:
            highest = fmpq_mat([[row.get(m,0) for m in ms] for row in rows(n)])
            assert highest.rank() == left == [63,71,74,83,87][n-29]
            print('H1=0 weight',n,'rank',left)
        red,rk=A.rref()
        new={}
        for i in range(rk):
            j=next(k for k in range(left) if red[i,k])
            new[j]=i
        old=len(basis)
        for j,m in enumerate(ms):
            if j not in new:
                forms[m]={len(basis):fmpq(1)}
                basis.append(m)
        for j,i in new.items():
            co={k:-red[i,left+k] for k in range(old) if red[i,left+k]}
            for h1,m in enumerate(ms):
                if h1 not in new and red[i,h1]:
                    co[next(iter(forms[m]))]=-red[i,h1]
            forms[ms[j]]=co
    print('basis',len(basis),'last weight',max(map(wt,basis)),flush=True)
    assert len(basis)==99 and max(map(wt,basis))==limit-5
    assert basis[0]==(0,0,0,0)
    def mult(k):
        M=fmpq_mat(len(basis),len(basis))
        for i,m in enumerate(basis):
            b=list(m)
            b[k]+=1
            for j,v in forms[tuple(b)].items(): M[j,i]=v
        return M
    return list(map(mult,range(4)))


def small_model():
    m=matrix_model()
    C=m[-1]
    n=C.ncols()
    assert all(A*B==B*A for i,A in enumerate(m) for B in m[:i])
    cp=C.charpoly()
    assert all(cp[i]==0 for i in range(97)) and cp[97]!=0
    print('characteristic polynomial',cp,flush=True)
    v=fmpq_mat(n,1)
    v[0,0]=1
    for _ in range(97): v=C*v
    y=C*v
    i0=next(i0 for i0 in range(n) if v[i0,0])
    q=next(j for j in range(n) if v[i0,0]*y[j,0]!=v[j,0]*y[i0,0])
    def pick(x):
        return fmpq_mat([[x[i,j] for j in range(x.ncols())] for i in (i0,q)])
    B=fmpq_mat([[v[i,0], y[i,0]] for i in range(n)])
    Y=pick(B).inv()
    Z=[Y*pick(t*B) for t in m]
    assert all(B*z==t*B for z,t in zip(Z,m))
    assert B.rank()==2 and Z[-1].det()!=0
    assert all(A*B==B*A for i,A in enumerate(Z) for B in Z[:i])
    return Z

def trace_rows(m):
    a=m[-1]
    r=a.ncols()
    I=a*a.inv()
    O=I*0
    H=[I,I,*m]
    # H low to high, G=wH.
    G=[O]+H
    def mul(b,c):
        res=[O]*(len(b)+len(c)-1)
        for i,B in enumerate(b):
            for j,C in enumerate(c):
                res[i+j]=res[i+j]+B*C
        return res
    def der(b):
        return [b[j]*j for j in range(1,len(b))]
    Hp=der(H)
    H2=mul(H,H)
    Gp=der(G)
    ai=a.inv()
    for ell in range(4):
        # A=1, B=ell, F=A G+(B-Aw)G'
        v=[I*ell,-I]
        F=[u+v1 for u,v1 in zip(G,mul(v,Gp))]
        F2=mul(F,F)
        E=[O]*7
        rem=F2[:]
        for i in range(6,-1,-1):
            t=rem[i+6]*ai
            E[i]=t*fmpq(1,4)
            for k,T in enumerate(G):
                rem[i+k]=rem[i+k]-t*T
        N=mul(v,[b-c for b,c in zip(mul(Hp,F2),[O]+mul(der(E),H2))])
        assert len(N)==18
        for i in range(12,-1,-1):
            t=N[i+5]*ai*fmpq(1,i-16)
            for j,g in enumerate(H):
                N[i+j]=N[i+j]-t*g*(i-1-3*j)
        assert all(k==O for k in N[5:])
        yield N[:5]



def test():
    X=small_model()
    r=2
    for z in X: print(z)
    det=(7*X[2]**2-10*X[1]*X[3]).det()
    assert det==fmpq(433635291366948864,9151784494610712868856761)
    print('single centre determinant',det)
    blocks=list(trace_rows(X))
    a=fmpq_mat([[blocks[k][j][l,i] for k in range(4) for l in range(r)]
                for j in range(5) for i in range(r)])
    assert a.rank()==8 and fmpq_mat(a.tolist()[:8]).rank()==8
    print('transposed blocks',a.nrows(),a.ncols(),'rank',a.rank(),'first 8 rows independent')
    print('Both exclusions passed over the rationals.')

if __name__=='__main__': test()
