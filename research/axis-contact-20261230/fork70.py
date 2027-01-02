"""Test weighted images for Y*X^2+Y^r without solving along the true branch."""
from fractions import Fraction as Q
from math import comb


def image(s,N,parity):
    # Output X^(2i+parity) Y^(N-si). Columns contain the images of monomials.
    m=N//s+1
    span={}
    for i in range(m):
        v={}
        if parity:
            a=2*i
            b=N-s*i
            v[i]=Q(2*b-a)
            if i:v[i-1]=Q(-(s+1)*a)
        else:
            if i==0:continue
            a=2*i-1
            b=N-s*i
            v[i]=Q(2*b-a)
            v[i-1]=Q(-(s+1)*a)
        reduce(span,v)
        if v:span[max(v)]=v
    return span


def reduce(span,v):
    for i in sorted(span,reverse=True):
        if v.get(i):
            c=v[i]/span[i][i]
            for j,b in span[i].items():
                v[j]=v.get(j,0)-c*b
    for i in list(v):
        if not v[i]:del v[i]
    return v


def allweights():
    n=even=odd=0
    for s in range(2,18):
        for N in range(125):
            J=N//s
            a=image(s,N,0)
            b=image(s,N,1)
            assert len(a)==J and len(b)==J+int(N%(s+1)!=0)
            n+=1
            for j in range(J+1):
                assert reduce(a,{j:Q(1)})
                even+=1
                assert bool(reduce(b,{j:Q(1)}))==(N%(s+1)==0 and j>=N//(s+1))
                odd+=1
    print("Weight pairs",n,"even monomials",even,"odd monomials",odd)


def equal(nu,m):
    s=2*nu
    r=s+1
    R,e=divmod(m,2)
    span=image(s,nu*m,0)
    vals=[]
    for i in range(R+1):
        a=reduce(span,{R-i:Q(comb(m,2*i+e))})
        assert set(a)=={0}
        vals.append(a[0])
    u=Q(1)
    for i in range(R+1):
        if i:
            u*=Q(R+1-i,i)*(i-1+Q(e,2)-Q(m-1,2*r))/(i-1+Q(1,2)+e)
        assert vals[i]==vals[0]*u
    if m==2:
        assert vals[0]/vals[1]==-r
    if m==3:
        assert vals[0]/vals[1]==Q(3*r,2*nu-1)
    if (m-1)%r:
        assert len(image(s,nu*(m-1),1))==(m-1)//2+1
    else:
        assert len(image(s,nu*(m-1),1))==(m-1)//2


def obstruction():
    # r=3, m=3, E=1+Y, X=phi(Y) with ord(phi)>=2.
    # Output weight eight: X^3 Y cannot be cancelled by adding X Y^3.
    v=image(2,3,1)
    assert reduce(v,{1:Q(1)}) and not reduce(v,{0:Q(1)})
    print("Extra odd obstruction at s=2, m=3 confirmed")


if __name__=="__main__":
    allweights()
    for nu in range(1,11):
        for m in range(1,32):
            equal(nu,m)
    print("Balanced even tests",310)
    obstruction()
