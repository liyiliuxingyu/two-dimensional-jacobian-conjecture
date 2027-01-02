"""Dual recurrence with C,T independent. Recheck the last obstruction without series inversion."""
from flint import fmpq as q, fmpq_mpoly_ctx as ctx
from functools import lru_cache
from math import comb
R=ctx.get(("C","T"))
C,T=R.gens()
def row(key):
    if key==(4,5):
        return [(0)+C*(0),
                (-q(4,9))+C*(0),
                (0)+C*(-q(1,3)),
                (0)+C*(q(1,3)),
                (q(1,3))+C*(0),
                (0)+C*(q(1,4)),
                (0)+C*(-q(1,3)),
                (-q(11,48))+C*(0),
                (0)+C*(-q(11,64))]
    if key==(5,4):
        return [(0)+C*(0),
                (q(193,27483300))+C*(0),
                (q(187,281880))+C*(q(799,91611000)),
                (q(3697,81432))+C*(q(6527,6107400)),
                (-q(79,916110))+C*(-q(193,45805500)),
                (-q(2047,407160))+C*(-q(1589,6107400)),
                (-q(6469,27144))+C*(-q(9571,678600)),
                (-q(2538,377))+C*(-q(27203,45240)),
                (q(503,27144))+C*(q(1733,1221480)),
                (0)+C*(q(101,2340)),
                (-q(444245,4524))+C*(-q(73,58)),
                (-q(79,3664440)*T - q(85968165,6032))+C*(-q(620483,1508))]
    if key==(5,3):
        return [(0)+C*(0),
                (-q(1,112))+C*(0),
                (-q(39,28))+C*(-q(3,112)),
                (-q(17145,112))+C*(-q(495,112)),
                (q(3,14))+C*(q(3,560)),
                (q(1215,56))+C*(q(81,112)),
                (q(27135,14))+C*(q(2025,28)),
                (q(9106425,56))+C*(q(720495,112)),
                (-q(2025,8))+C*(-q(1125,112)),
                (-q(2290275,112))+C*(-q(11745,14)),
                (-q(90499275,56))+C*(-q(473850,7)),
                (q(3,56)*T - q(2014500375,16))+C*(-q(299382075,56))]
def gen(m,d):
    P,Q=([q(3,64),0,1],[0,0,q(9,8),0,1]) if m==4 else ([-111375,12825,-450,5],[q(422364375,2),-22416750,850500,-12150,0,1])
    a=row((m,d))
    @lru_cache(None)
    def L(i,j):
        if i>=m-1:
            h=i-m+1
            return (C*J(h,j)-3*sum(b*P[b]*L(h+b-1,j+1) for b in range(1,m-1))-sum(b*Q[b]*L(h+b-1,j) for b in range(1,m)))/m
        if j>=3:
            return T*L(i,j-3)+sum(3*x*L(i+k,j-2) for k,x in enumerate(P))+sum(x*L(i+k,j-3) for k,x in enumerate(Q))
        return 0*C+a[(m-1)*j+i]
    @lru_cache(None)
    def J(i,j):
        return 3*(L(i,j+2)-sum(x*L(i+k,j) for k,x in enumerate(P)))
    def f(h,i,n):return g(h,i,0,n)
    @lru_cache(None)
    def g(h,i,j,n=0):
        if n>0:return g(h,i,j+1,n-1)-C*g(h,i+1,j,n-1)
        if h==0:return L(i,j)
        if h==1:return J(i,j)
        return 3*(J(i,j+2)-sum(x*J(i+k,j) for k,x in enumerate(P)))
    assert not any([f(2,0,0),f(2,0,1),f(2,1,0),f(1,0,0)])
    return f

def bounds(m,d):
    f=gen(m,d)
    count=3*(m-1)
    if m==4:
        assert f(1,1,0)==q(1,8) and f(1,0,1)==-C/8
    if d==4:
        assert f(1,1,0)==0 and f(1,0,1)==-q(1,8)
    if d==3:assert f(1,1,0)==0 and f(1,0,1)==0
    assert not any([f(0,0,0),f(2,0,2),f(2,1,1),f(2,2,0)])
    record=[]
    for n in range(1,count):
        table=[]
        for i in range(3):
            for j in range(i+1):
                for (k,l),c in f(i,i-j,n+j).to_dict().items():
                    k,l=int(k),int(l)
                    table.append((k+i-j,k+l-j,l-i))
        a,b,t=map(max,zip(*table))
        if m==4:assert a<=4*n and b<=4*n
        else:assert 2*a<=5*n and 2*b<=5*n-2
        if d==3:assert 2*b<=5*n-3
        assert 3*t<=n-1
        record.append((a,b,t))
    print("row",m,d,"degree triples",record)
    # The characteristic recurrence extends the inequalities beyond count-1.
    if d==3:
        for i0 in (2,3):
            lead=sum((-1)**(2-i)*comb(2,i)*i0**i*sum(c*C**int(k)
                     for (k,l),c in f(i,0,1+i).to_dict().items() if l==i) for i in range(3))
            assert lead==(C+15)*q(216*i0**2-120*i0+16,1120)
        linear=0*C
        for i in range(3):
            for j in range(i+1):
                for (k,l),co in f(i,i-j,1+j).to_dict().items():
                    if k+l-j==1:
                        linear+=(-1)**(2-i)*comb(2,i)*comb(i,j)*3**j*co*C**(int(k)+i-j)
        assert linear==C-q(18225,28)*C**2
        print("d=3, affine leading coefficient",linear)
    return f

def last(f):
    S=ctx.get(("s","v","beta"))
    s,v,beta=S.gens()
    one=S.constant(1)
    u=q(18225,28)
    def cut(p):
        return S.from_dict({k:c for k,c in p.to_dict().items() if k[0]<=6})
    def at(p,k):
        return S.from_dict({(0,int(b),int(c)):w for (a,b,c),w in p.to_dict().items() if a==k})
    data=[]
    for n in range(1,14):
        for j in range(3):
            z=sum((-u)**(2-i)*comb(2,i)*comb(i,j)*f(i,i-j,n+j) for i in range(j,3))
            coeff=0*s
            for (k,l),x in z.to_dict().items():
                k,l=int(k),int(l)
                for b in range(l+1):
                    r=3*n-2+j-k-l+b
                    assert r>=n//2
                    if r<=6:coeff+=x*comb(l,b)*u**(l-b)*s**r*v**b
            data.append((n,j,coeff))
    def expansion(U):
        us=[one]
        for i in range(14):us.append(cut(us[-1]*U))
        w=3*U-s*U.derivative(0)
        return cut(sum(cut(c*us[15-n-j])*beta**(n-1)*w**j for n,j,c in data))
    U=one
    for i in (1,2,3):
        U+=at(expansion(U),i)*q(43904,7240883625*i)*s**i
    eq=expansion(U)
    assert all(not at(eq,i) for i in range(4))
    p,a,b=[at(eq,i) for i in range(4,7)]
    print("cleared expression terms",len(p),len(a),len(b))
    # Remove the lower equations from the multiplied series before comparing degrees.
    c4=p
    c5=a-at(U**14,1)*p
    c6=b-at(U**14,1)*c5-at(U**14,2)*p
    r1=c4.resultant(c5,1)
    r2=c4.resultant(c6,1)
    print("FLINT degrees",r1.degrees()[2],r2.degrees()[2],"gcd",r1.gcd(r2))
    assert (r1.degrees()[2],r2.degrees()[2])==(40,48)
    assert r1.gcd(r2)==1
bounds(4,5)
bounds(5,4)
last(bounds(5,3))
print("dual and cleared-polynomial checks passed")
