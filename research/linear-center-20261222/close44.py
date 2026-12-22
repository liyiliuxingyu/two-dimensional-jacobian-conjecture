"""Recheck the entrance conditions for degrees 97..99 and list applications."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

data=Path(__file__).with_name("extend.log").read_text(encoding="utf8")
n=7
count=Counter()
seen=set()
for line in data.splitlines():
    if line.startswith("standard"):n=6
    if not line.startswith(("97 ","98 ","99 ")):continue
    assert line not in seen
    seen.add(line)
    row=line.split(" ",n)
    (edge,)=literal_eval(row[-1])
    l,R,K,L,roots=edge
    if n==7:
        d,A,B,p,q,b,a0=map(int,row[:-1])
        m=q*B
    else:
        d,A,B,b,m,a0=map(int,row[:-1])
        p,q=3,2
    assert m*(A+B)==d*B and A==a0 and d in (98,99)
    W=R*B-K*A
    assert (R-K)*B==l*W and B-L==K*sum(roots)
    g=gcd(B,*roots)
    if (A,B)==(48,18):
        assert (p,q,m,edge)==(3,2,27,(6,3,1,2,(12,2,2)))
        assert g==2 and W==6
        u=12
        J=u*(R-K)-W
        def can_end(u,J):
            s=F(J,5*u-1).denominator
            return 2%s==0 or 3%s==0
        assert not can_end(u,J)
        nodes=[j for j in range(2,5*u) if j*g%u==0 and j%u and F(j,u)<=F(m,B)-1]
        assert nodes==[6]
        T=F(J,nodes[0]-1)
        D=T*nodes[0]/u
        f=D.denominator
        assert (f,D,T)==(5,F(9,5),F(18,5))
        assert list(range(u%f,u,f))==[2,7] and 2*nodes[0]==u
        assert 7*D-T==9 and gcd(g,7)==1 and not can_end(7,9)
        code="G1676"
    else:
        assert g==1 and K==L==1 and W==R
        terms=[]
        for u in roots:
            J=u*(R-K)-W
            if J<=0:
                assert u==1 and J<0
                continue
            h=F(J,(p+q)*u-1)
            assert h.numerator==1 and h.denominator in (p,q)
            terms.append((u,h.denominator))
        if d==98:
            assert (p,q,A,B,R)==(3,2,44,12,4) and terms==[(7,2)]
            code="G1658"
        elif n==6:
            assert (p,q,A,B,R)==(3,2,45,10,5)
            assert all(v in [(2,3),(3,2)] for v in terms)
            code="G1663"
        else:
            assert (A,B,q,R)==(24,9,3,3)
            k={5:7,7:5,11:4}[p]
            assert terms in ([(k,p)],[(4,11),(4,11)])
            code="G1669" if len(terms)==2 else "G1675" if k==7 else "G1664"
    count[code]+=1
    print(d,A,B,p,q,roots,code)
assert count=={"G1658":1,"G1663":10,"G1664":2,"G1669":1,"G1675":1,"G1676":1}
print("Degree 97 empty. One row at 98 and fifteen rows at 99 checked.")
