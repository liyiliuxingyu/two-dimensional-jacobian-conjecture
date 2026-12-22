"""Independent computation in Q using (1327a) before changing the series."""
from fractions import Fraction as Q
from math import comb
from moments40 import split,calc


def choose(u,n):
    x=Q(1)
    for j in range(n):
        x=x*(u-j)/(j+1)
    return x


def power(A,u,n):
    # Truncated multiplication of successive ordinary powers of A-1.
    if not n:
        return Q(1)
    row=[Q(1)]+[Q(0)]*n
    total=0
    for i in range(1,n+1):
        row=[sum(row[j-l]*A[l] for l in range(1,j+1)) for j in range(n+1)]
        total+=choose(u,i)*row[n]
    return total


def evaluate(c,z,shift):
    N=2*c-1
    # Multiply (R-1/R)^s by (R+z/R)^j literally.
    a={0:1}
    def multiply(a,w):
        b={}
        for h,t in a.items():
            b[h+1]=b.get(h+1,0)+t
            b[h-1]=b.get(h-1,0)+w*t
        return b
    for _ in range(2*c-3):
        a=multiply(a,-1)
    M=[]
    for _ in range(N+1):
        a=multiply(a,z)
        M.append(a.get(0,0))
        a=multiply(a,z)
    assert M[0]==(-1)**(c-1)*comb(2*c-3,c-1)*(1-z)
    A=[Q(1)]
    for j in range(1,N+1):
        A.append(Q(0))
        u=Q(j,c)
        total=sum(choose(u,2*i+1)*M[i]*power(A,u-2*i-1,j-i) for i in range(j+1))
        if j==c:
            assert total==0
            A[j]=Q(shift)
        else:
            A[j]=-total/(M[0]*u*(u-1))
    return A


for c in range(4,9):
    p,orders,points=split(c)
    values=calc(c,p,points)
    for z,value in zip(points,values):
        A=evaluate(c,z,0)
        alt=evaluate(c,z,1)
        assert [j for j in range(len(A)) if alt[j]!=A[j]]==[c]
        r=A[-1]
        assert r.numerator*pow(r.denominator,-1,p)%p==value
        print("c",c,"evaluation",z,"mod",p,"residue",value)
print("Direct rational recurrence, constant shifts and inverse-series residues agree.")
