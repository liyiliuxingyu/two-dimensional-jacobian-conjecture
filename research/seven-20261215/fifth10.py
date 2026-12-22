"""G139. Enumerate G=5 with G138a-c. The row numbers refer to G118a's coarse ordering."""
from pathlib import Path
from math import gcd
from collections import Counter
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"fibers-20261215"))
import genus9 as prev

def circular(p,q,A,B):
    # Each cyclic exponent is computed in a cyclic group of order p*t.
    T={i//gcd(i,q) for i in A}|{i//gcd(i,p) for i in B}
    if len(T)!=1:return
    t=T.pop()
    assert sum(A)==sum(B)
    M=sum(A)
    N=M//t
    f=len(A)+len(B)-1
    if f>N:return
    n=gcd(t,N//gcd(N,p*q))
    r=p*t
    exponent=sum(pow(-(q//(i//t)),-1,r) for i in A)
    for j in B:
        assert r%j==0
        if j<r:exponent+=j*pow(q*t,-1,r//j)
    assert gcd(r,exponent)==p*n
    extra=(t-1)*(f-1)+t-n
    ga=p*(f-1+extra)-len(A)+2-M
    gb=q*(f-1+extra)-len(B)+2-M
    if min(ga,gb)<0 or ga%2 or gb%2:return
    if t>1 and ((len(A)==1 and not ga) or (len(B)==1 and not gb)):return
    return t,n,f,ga//2,gb//2

def details(G,row):
    p,q,h,m,H,A,B=row
    for K,z in prev.after_rotation(G,row):
        pieces=[]
        smax=0
        for a,b,t,ns,*_ in z:
            x=circular(p,q,a,b)
            if not x or tuple(sorted(ns))!=(x[1],)+(t,)*(len(ns)-1):break
            pieces.append(x)
            smax=gcd(smax,x[1])
        else:
            deg=sum(t*f for t,n,f,*_ in pieces)
            count=sum(x[1] for x in pieces)
            for s in range(1,smax+1):
                if smax%s:continue
                g0,rem=divmod(h-deg-count+2*s,2*s)
                if rem or g0<0:continue
                assert m%(s*s)==0 and K==s*g0+count-len(z)-s+1
                assert G==sum(x[3] for x in pieces)+p*K+(p-1)*(len(z)-1)
                assert H==sum(x[4] for x in pieces)+q*K+(q-1)*(len(z)-1)
                yield tuple((a,b,x) for (a,b,*_),x in zip(z,pieces)),s,g0,K
def main(G):
    rows=sorted(prev.coarse(G))
    old={i:prev.after_rotation(G,r) for i,r in enumerate(rows,1)}
    old={j:len(x) for j,x in old.items() if x}
    out={j:sorted(details(G,rows[j-1])) for j in old}
    out={j:x for j,x in out.items() if x}
    print('G, coarse, previous rows, previous allocations, refined rows, records',G,len(rows),len(old),sum(old.values()),len(out),sum(map(len,out.values())))
    print('lost rows',sorted(old.keys()-out.keys()))
    if G==4:
        assert (len(rows),len(old),len(out),sum(map(len,out.values())))==(37,20,20,36)
    if G==5:
        assert (len(rows),len(old),sum(old.values()),len(out),sum(map(len,out.values())))==(131,31,63,29,60)
        assert sorted(old.keys()-out.keys())==[43,100]
        assert all(rows[j-1][4]>1 for j in out)
        for j,x in out.items():
            print(j,*rows[j-1])
            for y in x:print('  ',y)
        print('counts by main components / K',sorted(Counter((len(z),K) for x in out.values() for z,s,g0,K in x).items()))
    return out
if __name__=='__main__':
    main(4)
    main(5)
