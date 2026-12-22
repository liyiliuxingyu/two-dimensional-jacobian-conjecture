"""Compare ascending and descending enumeration with the same total cap."""
from pathlib import Path
from math import gcd
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "traces-20261222"))
from forward42 import small, strict
from crosscheck42 import back, profile, okay


def backward(cap, limit):
    first,second = [],[]
    for B in range(6,(cap-9)//2+1):
        for b in range(1,B):
            if B%b:
                continue
            for h in range(b+2,(cap+1)):
                if b>1 and h==b+2:
                    continue
                A = h*(B//b)
                if A<B+9 or min(2*B,max(B+2,16))*(A+B)>cap*B:
                    continue
                assert A<=limit  # checked for every surviving pair before the bound is used
                for row in back(B,limit):
                    a,t = row
                    u = gcd(B,t[0][0])
                    if not B+9<=a<=A or u%b or a%(B//u):
                        continue
                    if a<A and (b!=1 or u==1):
                        continue
                    data = profile(B,row)
                    if not data:
                        continue
                    for q in range(2,(cap+1)//(A+B)+1):
                        if (A+B)*q>=(cap+1) or (B<8 and q==2):
                            continue
                        for p in range(q+1,q*max(j for m,j,w,g,v in data)+1):
                            if gcd(p,q)!=1 or (p==3 and B<10):
                                continue
                            if okay(B,row,p,q):
                                first.append(((A+B)*q,A,B,p,q,b,a,t))
                    if B<10:
                        continue
                    for m in range(max(16,B+2),2*B):
                        if m%b or (a*m)%B:
                            continue
                        if (A+B)*m<(cap+1)*B and okay(B,row,3,2,m,True):
                            second.append(((A+B)*m//B,A,B,b,m,a,t))
    return first,second



def check(cap,limit):
    asc = (sorted(small(cap)), sorted(strict(cap)))
    desc = tuple(sorted(t) for t in backward(cap, limit))
    for name, a, b in zip(("generators", "strict"), asc, desc):
        assert a == b, (set(a)-set(b), set(b)-set(a))
        print("matched", name, "upper bound", cap, "all", len(a))
        for low, high in ((72, 79), (80, cap)):
            rows = [row for row in a if low <= row[0] <= high]
            print(low, high, name, len(rows))
            for row in rows:
                print(*row)
    return asc


if __name__ == "__main__":
    a, b = check(83, 65)
    assert [row[0] for row in a if row[0] >= 72] == [72]*6 + [80]*2
    assert [row[0] for row in b if row[0] >= 72] == [72, 72, 75] + [80]*5
    print("B=4,5 are handled separately in the text.")
