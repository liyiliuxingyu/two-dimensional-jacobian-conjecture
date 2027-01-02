"""Local integer screens of G6199-6205. No map is inferred."""
from math import gcd
from fractions import Fraction as Q
from collections import Counter

def trans(n,power,step):
    # Read the shift sum of C^power relative to Z=C^step by its definition.
    g = gcd(n,step)
    D = n//g
    origin = range(g)
    lab = {(r+j*step)%n:(r,j) for r in origin for j in range(D)}
    assert len(lab)==n
    got = sum(lab[(r+power)%n][1] for r in origin)%D
    assert got==power*pow(step//g,-1,D)%D
    return got

def screen():
    counts=Counter()
    witnesses=[]
    for p,q in [(3,2),(4,3),(5,2),(5,3)]:
        P=p+q
        for m in range(1,14):
            for h in range(1,p+1):
                if not ((p%h==0 and (q*m-1)%h==0)
                        or (q%h==0 and (p*m-1)%h==0)):
                    continue
                for r in range(1,4):
                    if gcd(h,r)>1:
                        continue
                    s=r*(P*m-1)//h
                    for b in range(2,11):
                        for n in range(1,b):
                            if gcd(b,n)!=1 or n*m<=b:
                                continue
                            D=s//gcd(s,b-n*m)
                            assert h*n*D>r*P
                            for a in range(D,s+1,D):
                                if a<2 or a*b<s:
                                    continue
                                for u in range(1,a):
                                    if a//gcd(a,1-n*u)!=D:
                                        continue
                                    counts['period']+=1
                                    if b*n-b*b*Q(1,m)<=Q(s,a)*(n-Q(1,u)):
                                        continue
                                    counts['strict']+=1
                                    assert u*n>1
                                    x=(n*m-b)*D//s
                                    y=(n*u-1)*D//a
                                    gap=b*u*x-m*y
                                    assert gap>0
                                    if (m*pow(-x,-1,D)-b*u*pow(-y,-1,D))%D:
                                        continue
                                    assert gap%D==0 and gap>=D
                                    counts['shift']+=1
                                    if a*b==s:
                                        # Equal cardinality would require m=b*u mod s.
                                        assert 0<b*u<m<s and (m-b*u)%s
                                        counts['excluded_equal']+=1
                                        continue
                                    if a==D:
                                        if b%(s//a) or a<m+1:
                                            counts['excluded_full']+=1
                                            continue
                                        assert 2*s<=a*b
                                    counts['remaining']+=1
                                    if len(witnesses)<4 and D>1 and gap==D:
                                        witnesses.append((p,q,m,h,r,s,b,n,a,u,D,x,y))
    print("one outer orbit, no earlier layer, 1<=n<b")
    print(sorted(counts.items()))
    print("arithmetic equalities gap=D (no geometric claim)")
    for row in witnesses:
        print(row)

if __name__=="__main__":
    count=0
    for size in range(2,42):
        for step in range(1-size,size):
            for power in range(-4,7):
                trans(size,power,step)
                count+=1
    print("shift sums checked directly",count)
    screen()
