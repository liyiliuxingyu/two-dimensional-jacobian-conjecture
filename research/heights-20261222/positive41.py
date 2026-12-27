"""Direct rational polynomials for the last moment, without a cyclotomic reduction."""
from flint import fmpq as Q, fmpq_poly as P
from math import comb
x=P([0,1])
def poch(a,i):
    h=Q(1)
    for r in range(i): h*=a+r
    return h

def calc(c):
    N=2*c-1
    M=[sum(comb(2*i+1,2*l)*poch(Q(1,2),l)*poch(c-Q(1,2),i-l)*x**l for l in range(i+1))/poch(Q(c),i) for i in range(N+1)]
    A=[P([1])]+[P([]) for _ in range(N)]
    def power(u,n):
        a=[P([1])]
        for k in range(1,n+1):a.append(sum(((u+1)*i-k)*A[i]*a[k-i] for i in range(1,k+1))/k)
        return a[n]
    for j in range(1,N+1):
        if j==c:continue
        u=Q(j,c)
        coeff=u
        tot=coeff*power(u-1,j)
        for i in range(1,j+1):
            coeff=coeff*(u-2*i+1)*(u-2*i)/((2*i)*(2*i+1))
            tot+=M[i]*coeff*power(u-2*i-1,j-i)
        A[j]=-tot/(u*(u-1))
    return A,M
if __name__ == "__main__":
    y=P([Q(1,3),1])
    for c in range(4,29):
        a,m=calc(c)
        N=2*c-1
        h=a[N](y)
        assert a[c]==0 and h.degree()==N
        assert all(h[j]>0 for j in range(N+1))
        print("c=%d degree=%d positive=%d"%(c,h.degree(),sum(t>0 for t in h)),flush=True)
