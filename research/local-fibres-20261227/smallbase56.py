"""G3049--G3061. Necessary integer tests only. No floating point."""
from math import gcd
from fractions import Fraction
from collections import Counter

def width():
    cache={}
    # u*a+ft=e and d*t <= a give the bounds used here.
    for e in (2,3,4):
        rows=set()
        for f in range(1,e):
            for t in range(1,e):
                for u in range(1,e):
                    if gcd(e,u)>1 or (e-f*t)%u:continue
                    a=(e-f*t)//u
                    for d in range(1,a//t+1):
                        j=u*d
                        if j<2 or gcd(f,j)>1:continue
                        assert (j+f)*t<=e and (j+f<e or (t==1 and d==a))
                        for lam in range(1,j):
                            W=e*d*lam
                            L=lam*a
                            F=d*t*lam
                            nu=Fraction(j,W)
                            assert f*F==W-j*L and F<=L
                            assert (lam*nu).denominator==e
                            if nu.denominator!=e:continue
                            if L%F==0 and L!=F:continue
                            rows.add((j,f,W,L,L-F,lam))
        cache[e]=sorted(rows)
    assert cache=={2:[],3:[(2,1,3,1,0,1),(2,1,6,2,0,1)],
                   4:[(2,1,8,3,1,1),(3,1,4,1,0,1),(3,1,12,3,0,1)]}
    print("last first edge (j,f,W,L,A',lambda):",cache)

def gen():
    for r in (1,7):
        q=10*r+1
        yield "I", q+r,q,8+(8*q-1)//r,11
    for a in range(1,8):
        for q in range(2,(2*a*(a+4)+1)//(8-a)+1):
            if (8*q-1)%a:continue
            p=q+(8*q-1)//a
            if (12*p-2)%(p-2*q)==0:
                yield "II",p,q,a+8,(12*p-2)//(p-2*q)
    for i in range(1,96):
        for j in range(1,95//i+1):
            h=96-i*j
            if (8+j)%h or (12+i)%h:continue
            r,n=(8+j)//h,(12+i)//h
            yield "III",2*r+n,r+n,16+i,12+j

def check():
    rows=list(gen())
    assert len(set(rows))==len(rows)==17
    assert Counter(a[0]for a in rows)=={"I":2,"II":5,"III":10}
    for name,p,q,M,m in sorted(rows):
        assert p>q>1 and gcd(p,q)==1 and (p-q)*M==8*p-1
        assert 2*M-8>M and 3*m-12>m
        cases={"I":((2*p-q)*m,12*p-1,p,1),
               "II":((p-2*q)*m,12*p-2,p//gcd(p,2),2//gcd(p,2)),
               "III":((2*q-p)*m,12*q-1,q,1)}
        a,b,g,z=cases[name]
        assert a==b and g*(3*m-12)==((p+q)*m-1)*z
        assert gcd(m,g)==gcd(z,g)==1
        print(name,p,q,M,m)
    # Independent reverse search on bounds implied by the proof.
    # II gives q <= 155. III has r <= 103 and n <= 107.
    # I has q <= 71. All three have p <= 1400.
    back=set()
    for q in range(2,211):
        for p in range(q+1,1401):
            if (8*p-1)%(p-q): continue
            for tag,c,b in [('I',2*p-q,12*p-1),('II',p-2*q,12*p-2),
                            ('III',2*q-p,12*q-1)]:
                if c>0 and b%c==0:
                    back.add((tag,p,q,(8*p-1)//(p-q),b//c))
    assert back==set(rows)
    print("two slopes, forward and reverse: OK")

def mixed():
    # Use the divisibility bounds from G3059, then recheck original equations.
    hits=[]
    for L,m,bound in ((1,3,10),(3,7,12),(3,11,210)):
        for q in range(2,bound+1):
            if (q*m-1)%(2*m-4*L):continue
            p=(q*m-1)//(2*m-4*L)
            assert (2*p-q)*m==4*L*p-1 and p>q
            for c,h in ((p-2*q,4*L*p-2),(2*q-p,4*L*q-1)):
                if c>0 and h%c==0:hits.append((L,p,q,m,h//c))
    assert hits==[(1,13,9,3,7)]
    print("mixed positive masses:",hits)

if __name__=="__main__":
    width()
    mixed()
    check()
