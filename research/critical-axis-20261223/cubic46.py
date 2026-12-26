"""Solve G1682a in characteristic zero for h=3, independently of the ODE."""
from math import comb
from flint import fmpq as Q

def val(n):
    n=abs(int(n))
    assert n
    return (n & -n).bit_length()-1

def moment(c,i):
    # Factor out eta^i, and then (1-eta).
    a=[0]*3
    for j in range(2*i+2):
        r=c-1+i-j
        if not 0<=r<=2*c-3:
            continue
        a[(j-i)%3]+=(-1)**r*comb(2*c-3,r)*comb(2*i+1,j)
    assert a[0]==-a[1] and a[2]==0
    return a[0]

def power(C,u,n):
    a=[Q(1)]
    for h in range(1,n+1):
        a.append(sum((((u+1)*l-h)*C[l]*a[h-l]
                     for l in range(1,min(len(C),h+1))),Q(0))/h)
    return a[n]

def direct(c,nmax):
    e=val(c)
    assert c%3==0 and e>=3 and nmax<=2*c-1
    assert c.bit_count()<=(2**(e-1)-1)*(e-2)-1
    mu=[Q(moment(c,i),moment(c,0)) for i in range(nmax+1)]
    C=[Q(1)]
    vals=[]
    for j in range(1,nmax+1):
        u=Q(j,c)
        b=u
        rhs=b*power(C,u-1,j)
        for i in range(1,j+1):
            b=b*(u-2*i+1)*(u-2*i)/((2*i)*(2*i+1))
            rhs+=mu[i]*b*power(C,u-2*i-1,j-i)
        if j==c:
            assert not rhs
            C.append(Q(0))
        else:
            C.append(-rhs/(u*(u-1)))
        if j%2:
            x=C[-1]
            v=val(x.p)-val(x.q)
            normalized=2*(v-e)+j*(5*e+2)
            assert normalized==e+2*int(j>1)
            vals.append(normalized)
    print("c cutoff count twice-normalized",c,nmax,len(vals),vals)

if __name__=="__main__":
    direct(24,47)
    for c in (48,72,96,192,384):
        direct(c,19)
