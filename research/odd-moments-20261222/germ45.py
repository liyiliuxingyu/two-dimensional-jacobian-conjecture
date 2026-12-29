"""Exact polynomial cutoffs of the convergent germ construction."""
from math import comb
from fractions import Fraction as F
from collections import defaultdict

def coeff(k,i,n):
    c=F(1)
    for j in range(k):
        c*=F(n*(2*k-2*j-1),2*(i+1+j*n))
    return c

def build(e,d,n,order):
    K=e-1
    a,b=divmod(d*K+1,n)
    assert not b and a>0 and n>2*d
    gap=n-2*d
    h=[F(1)]
    for m in range(1,order+1):
        h.append(-sum(comb(K,2*k)*coeff(k,d*(K-2*k)+(m-k)*gap,n)*h[m-k]
                     for k in range(1,min(K//2,m)+1)))
    target=defaultdict(F); B=defaultdict(F)
    for j in range(K+1):
        for l,hl in enumerate(h):
            i=d*(K-j)+l*gap
            factor=hl*(-1)**(K-j)*comb(K,j)
            target[j,i]+=factor
            z=j
            while z>0:
                c=factor/(2*(i+1))
                B[z-1,i+1]+=c
                factor=n*(z-1)*c
                z-=2;i+=n
    for i in range(a):
        u=F((-1)**(K+i+1)*comb(a-1,i),n*(2*i+1))
        for l in range(a-i):
            B[2*i+1+2*l,n*(a-1-i-l)]+=u*comb(a-1-i,l)
    # Compute 2 w B_y - n y^(n-1) B_w directly in the ordinary monomial basis.
    error=defaultdict(F)
    for (j,i),c in B.items():
        if j:error[j-1,i+n-1]-=n*j*c
        if i:error[j+1,i-1]+=2*i*c
    for ji,z in target.items():error[ji]-=z
    left={ji:z for ji,z in error.items() if z}
    stop=d*K+(order+1)*gap
    assert all(j==0 and i>=stop and (i-d*K)%gap==0 for j,i in left)
    beta=2*a-1
    assert min(d*j+i for (j,i),z in B.items() if z)==d*beta
    assert B[beta,0]==F((-1)**(K+1),n)*sum(
        F((-1)**i*comb(a-1,i),2*i+1) for i in range(a))!=0
    print('e d n beta',e,d,n,beta,'weight',d*beta,'unit[1]',h[1],
          'y-cutoff',stop,'residual terms beyond cutoff',len(left))

if __name__=='__main__':
    for args in ((4,2,7),(6,3,8),(8,4,29),(46,2,7),(46,2,13),
                 (46,3,8),(46,3,17),(46,3,34),(58,5,11)):
        build(*args,7)
