"""Square cofactor p^2: finite checks of the primitive denominator argument."""
from fractions import Fraction as F
from sympy import primerange, primepi, factorint

if not __debug__:
    raise RuntimeError("Enable assertions")

assert F(11,4)**11<19**4 and 1-F(2,19)-F(5,22)>F(2,3)
for p in primerange(7,19):
    h=p**2
    A=p*(p-2)-(int(primepi(h))-1)
    B=h-1-A
    assert A>0 and 10000**A>=h**B
    rows=[]
    for P in primerange(p+1,10001):
        if P**A>=h**B:
            break
        for v in range(1,h):
            b=1+P*v
            if v*b%p and max(factorint(b))>h:
                rows.append((P,v))
                break
        else:
            raise AssertionError((p,P))
    print("p,A,B,count,largest P and v",p,A,B,len(rows),
          max((P for P,v in rows),default=0),max((v for P,v in rows),default=0))
