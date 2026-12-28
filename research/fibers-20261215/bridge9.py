"""Contact and Hodge tests on the resolution of the row 4 node."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr,product
from math import gcd
from functools import lru_cache

if not __debug__:
    raise RuntimeError("enable assertions")

def supports(n):
    for j in range(1,7):
        for l in range(1,n):
            yield (j,l,0)
        for l in range(n):
            for b in range(1,j):
                yield (j,l,b)

def local(S):
    j,l,b=S
    if b:
        a=j-b
        if gcd(a,b)==1: return [(a-1)*(b-1)//2]
        lo=((a-1)*(b-1)+gcd(a,b)-1)//2
    else:
        if j==1: return [0]
        if j==3: return [d for d in range(31) if (d+1)%3]
        lo=0
    return list(range(lo,31))

def mutual(S,T):
    j,l,b=S
    k,m,c=T
    if l!=m or bool(b)!=bool(c): return [0]
    if not b: return range(31)
    x,y=b*(k-c),c*(j-b)
    return [min(x,y)] if x!=y else range(x,31)

def det(A):
    if len(A)==1: return A[0][0]
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in A[1:]])
               for j,x in enumerate(A[0]))

def paths(n,r,m):
    for T in cwr([(S,s) for S in supports(n) for s in range(1,4)
                  if S[0]*s<=m-1 and s<=m-4],r):
        L,s=zip(*T)
        if sum(s)+r>m-1 or sum(j*w for (j,l,b),w in T)!=m-1: continue
        yield L,s

def check(M,n,m=7):
    N=m-M
    target=N-1
    def inv(x,y):
        a,b=sorted((x,y))
        return F((6-M*a)*(6-N*(n-b)),6*m-M*N*n)
    for r in range(1,4):
      pairs=[(i,j) for i in range(r) for j in range(i+1,r)]
      for L,s in paths(n,r,m):
        if sum((j*l+b)*w for (j,l,b),w in zip(L,s))!=n*target: continue
        D=[[(l,j-b),(l+1,b)] for j,l,b in L]
        d=[sum(w*v for col,w in zip(D,s) for x,v in col if x==l)
           for l in range(n+1)]
        bridge=[(m-1-target)*l-sum((l-x)*d[x] for x in range(l))
                for l in range(n+1)]+[0]
        assert min(bridge)==0 and bridge[n]==0
        ci=[sum(v*bridge[x] for x,v in col) for col in D]
        P=[[sum(v*w*inv(x,y) for x,v in col for y,w in row if v and w)
             for row in D] for col in D]
        for E in range(m-sum(s)-r):
          for c in product(*[range(1) if w==1 else range(0,E+1,w-1) for w in s]):
            if sum(c)>E: continue
            gam=[F(a,w) for a,w in zip(c,s)]
            k=-2-n+sum(s)+E-sum(c)
            if k>=inv(n,n): continue
            goal=6*m-12+k-sum(w*v for w,v in zip(s,ci))
            ll=[local(S) for S in L]+[mutual(L[i],L[j]) for i,j in pairs]
            coeff=[F(2*w*w,w+1) for w in s]+[s[i]*s[j]*(F(1,1+s[i])+F(1,1+s[j])) for i,j in pairs]
            left=6*m-12+k-sum(F(w*w,1+w)*(6*j-2+g)+F(w,w+1)*z
                     for (j,l,b),w,g,z in zip(L,s,gam,ci))
            if left<0: continue
            def tuples(left,i=0):
                if i==len(ll):
                    if left==0: yield ()
                    return
                for a in ll[i]:
                    rem=left-coeff[i]*a
                    if rem<0: break
                    for tail in tuples(rem,i+1):
                        yield (a,)+tail
            for values in tuples(left):
                ds=values[:r]
                I=[[0]*r for _ in range(r)]
                for (i,j),a in zip(pairs,values[r:]): I[i][j]=I[j][i]=a
                A=[(6*j-2+2*t-w*g-z-sum(y*q for y,q in zip(row,s)))/(1+w)
                   for (j,l,b),t,w,g,z,row in zip(L,ds,s,gam,ci,I)]
                if any(x%1 for x in A): continue
                for i in range(r): I[i][i]=A[i]+gam[i]
                assert sum(s[i]*s[j]*I[i][j] for i in range(r) for j in range(r))==goal
                H=[[P[i][j]-I[i][j] for j in range(r)] for i in range(r)]
                if any(det([row[:p] for row in H[:p]])<=0 for p in range(1,r+1)): continue
                yield L,s,E,c,k,values,tuple(map(int,A))

if __name__=="__main__":
    def test(m,M,n,expected):
        result=list(check(M,n,m))
        print("m,M,n",m,M,n,"count",len(result))
        assert len(result)==expected
        if result:
            print(" supports",sorted(set(L for L,*_ in result)))
        return result
    for n,a in enumerate([0,1,0],2):
        values=test(6,2,n,a)
        for L,s,E,c,k,ds,A in values:
            assert k==-3 and L==((5,1,4),)
    for M,counts in [(1,[6,15,8,1,0]),(3,[9,0]),(4,[4,0])]:
        for n,a in enumerate(counts,2):
            values=test(7,M,n,a)
            for L,s,E,c,k,ds,A in values:
                assert all((l,b)==((1,0) if M==3 else
                               (n-1,j*(6-n)//6) if M==1 else
                               (0,2*j//3)) for j,l,b in L)
                if M==3:
                    assert all(i>0 for i in ds[len(L):])
                if M==1:
                    assert n<=5
                    if n==3 and k>=-1:
                        print("M=1 n=3 remaining",L,s,E,k,ds,A)
                    if n==2 and k>=-1:
                        print("M=1 n=2 remaining",L,s,E,k,ds,A)
                if M==4:
                    print("M=4 n=2 remaining",L,s,E,k,ds,A)
