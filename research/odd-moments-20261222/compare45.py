"""Compare G1682a with G1684, for arbitrary moments over the rationals."""
from flint import fmpq as Q, fmpq_poly as P
from math import factorial

def verify(c):
    N=2*c-1
    t=P([0,1])
    mu=[Q((-1)**i*(i+5),2*i+5) for i in range(N+1)]
    def cut(h):return h.truncate(N+1)
    def E(h):return cut(t*h.derivative())
    def power(h,v):
        a=[Q(1)]
        for n in range(1,N+1):
            a.append(sum(((v+1)*j-n)*h[j]*a[n-j] for j in range(1,n+1))/n)
        return P(a)
    def direct(b):
        C=P([1])
        for j in range(1,N+1):
            u=Q(j,c)
            coeff=u
            total=coeff*power(C,u-1)[j]
            for i in range(1,j+1):
                coeff=coeff*(u-2*i+1)*(u-2*i)/((2*i)*(2*i+1))
                total+=coeff*mu[i]*power(C,u-2*i-1)[j-i]
            if j==c:
                assert not total
                C[j]=b
            else:C[j]=-total/(u*(u-1))
        return C
    C=P([1])
    for n in range(1,N+2):
        inv=power(C,-1)
        H=power(1-cut(E(C)*inv)/c,-1)
        total=P([])
        for i in range(1,min(N,n)+1):
            tmp=cut(t**i*H*power(C,-1-2*i))
            for j in range(2,2*i+1):tmp=j*tmp-cut(H*E(tmp))/c
            total+=mu[i]*tmp/factorial(2*i+1)
        diff=cut(total-(1-inv))
        assert not diff.truncate(n)
        if n<=N:C[n]=diff[n]
    for b in (0,1,-7):
        assert C+(b-C[c])*t**c==direct(b)
    print('c',c,'free',C[c],'nonresonant coefficients',N-1,'matched three times')
if __name__=='__main__':
    for c in range(4,11):verify(c)
