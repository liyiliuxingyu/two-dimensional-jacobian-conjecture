"""Enumerate rooted pole diagrams of G6492--6493 by integer matrix algebra."""
from sympy import eye, diag, zeros
from itertools import combinations_with_replacement
from collections import defaultdict
from math import isqrt
def shapes(n):
    if n>=1:
        yield "A"+str(n), (n-1,)
    for a,b,c in combinations_with_replacement(range(1,n),3):
        if a+b+c!=n-1: continue
        if a==b==1:
            yield "D"+str(n), (a,b,c)
        elif a==1 and b==2 and c in (2,3,4):
            yield "E"+str(n), (a,b,c)

def candidates():
    for first in (0,1):
        for n in range(1,8-first):
            for label,arms in shapes(n):
                m = 2*eye(n)
                j = 1
                for length in arms:
                    t = 0
                    for _ in range(length):
                        m[t,j]=m[j,t]=-1
                        t = j
                        j += 1
                if first:
                    m=diag(2,m)
                    label="A1+"+label
                inv=m.inv()
                for j in range(first,n+first):
                    root=zeros(m.rows,1)
                    if first: root[0]=1
                    root[j]=1
                    poles=2*inv*root
                    if any(not p.is_Integer for p in poles): continue
                    if (root.T*poles)[0]!=3: continue
                    u=7-m.rows
                    det=int(m.det())
                    for beta in range(1,isqrt(det//2)+1):
                        c,rem=divmod(det,2*beta**2)
                        if rem or (not u and c!=1): continue
                        if u%2 and c%2: continue
                        if u==2 and c%4 not in (0,3): continue
                        yield label,(u,beta,c),j
rows=defaultdict(set)
for label,parameters,j in candidates():
    rows[label,parameters].add(j)
assert len(rows)==7
for (label,t),roots in sorted(rows.items()):
    print(label,"rank beta c",t,"admissible root indices",sorted(roots))
print("Necessary matrix conditions only. Some entries are excluded by the branch curve.")
