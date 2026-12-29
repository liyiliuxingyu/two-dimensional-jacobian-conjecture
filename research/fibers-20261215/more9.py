"""G121f-g. Check the finite contact and characteristic exponent lists."""
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")

def pairs(m):
    h=m-1
    total=3*m-7
    for j in range(1,h//2+1):
        r=h-j
        for u,v in product(range(total+1),repeat=2):
            if j==r and u>v: continue
            if (j==1 and u>0) or (j==3 and u==2) or (r==3 and v==2):
                continue
            i=total-u-v
            if i<0 or i%2: continue
            a=3*j-1+u-i//2
            b=3*r-1+v-i//2
            A,B,C=6*j*j-m*a,6*r*r-m*b,6*j*r-m*i
            if A>0 and A*B>C*C:
                yield j,r,u,v,i

def exponents():
    for a in range(1,7):
        d=gcd(a,6)
        if d not in (2,3): continue
        for b in range(a+1,32):
            if b%d==0: continue
            s=(6-d)*a+(d-1)*b
            if s not in (29,31): continue
            m,n=7*a,(6-d)*a+(d+1)*b
            w=216-(6-d)*m-d*n
            assert w==216-42*a-d*(d+1)*(b-a)
            if w<=0: continue
            p,q=36-m,w//d
            assert q*d==w and p>6
            basis=[12*i+p*l+q*r for i,l,r in
                   product(range(3),range(6//d),range(d))]
            assert len({k%18 for k in basis})==18
            print("restricted degrees below 18:",sorted(k for k in basis if k<18))
            yield a,b,d,m,n,p,q,(s-5)//2

if __name__=="__main__":
    r6=list(pairs(6))
    r7=list(pairs(7))
    assert r6==[(1,4,0,3,8),(1,4,0,5,6),
                (2,3,0,1,10),(2,3,0,3,8),(2,3,1,0,10)]
    assert r7==[(1,5,0,6,8),(1,5,0,8,6),
                (2,4,0,0,14),(2,4,0,2,12),(2,4,0,4,10),
                (2,4,0,6,8),(2,4,1,3,10),(2,4,1,5,8),
                (3,3,0,0,14),(3,3,1,1,12),(3,3,1,3,10),(3,3,3,3,8)]
    print("G121f m=6:",r6)
    print("G121f m=7:",r7)
    rows=list(exponents())
    assert rows==[(2,21,2,14,71,22,9,12),(2,23,2,14,77,22,3,13),
                  (3,10,3,21,49,15,2,12)]
    print("G121g:",rows)
