"""Check forward and backward tables including the first remaining degrees.
The deliberately generous cut m>=16 agrees with volume 43.
"""
import sys
from pathlib import Path
from math import gcd

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"remainders-20261222"))
from frontier43 import back, profile, okay, small, strict

def reverse(cap):
    first,second=[],[]
    for B in range(6,(cap-9)//2+1):
        # First find the possible A by B and number of horizontal labels.
        options=[]
        for b in range(1,B):
            if B%b:
                continue
            for h in range(b+2,cap+1):
                if h==b+2 and b!=1:
                    continue
                A=h*(B//b)
                if A>=B+9 and min(2*B,max(16,B+2))*(A+B)<=cap*B:
                    options.append((A,b))
        if not options:
            continue
        limit=max(a for a,_ in options)
        for row in back(B,limit):
            a,t=row
            if a<B+9:
                continue
            u=gcd(B,t[0][0])
            if a%(B//u):
                continue
            data=profile(B,row)
            if not data:
                continue
            for A,b in options:
                if a>A or u%b or (a<A and (b!=1 or u==1)):
                    continue
                for q in range(2,1+cap//(A+B)):
                    if B<8 and q==2:
                        continue
                    for p in range(q+1,1+q*max(z[1] for z in data)):
                        if gcd(p,q)!=1 or (p==3 and B<10):
                            continue
                        if okay(B,row,p,q):
                            first.append(((A+B)*q,A,B,p,q,b,a,t))
                if B<10:
                    continue
                for m in range(max(16,B+2),2*B):
                    if m%b or a*m%B:
                        continue
                    if (A+B)*m<=cap*B and okay(B,row,3,2,m,True):
                        assert (A+B)*m%B==0
                        second.append(((A+B)*m//B,A,B,b,m,a,t))
    return tuple(map(sorted,(first,second)))

def compare(cap):
    print("upper bound",cap)
    a,b=sorted(small(cap)),sorted(strict(cap))
    assert (a,b)==reverse(cap)
    for name,rows in (("generators",a),("standard cubic",b)):
        print(name,len(rows),"matches")
        for row in rows:
            if row[0]>=90:
                print(*row)
    return a,b

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    a,b=compare(104)
    assert [x[0] for x in a if 90<=x[0]<=95]==[90]*10
    assert [x[0] for x in b if 90<=x[0]<=95]==[90]*6+[91,95]
    assert len(a)==79 and len(b)==53
