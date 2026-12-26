"""Finite exact checks of the reduction in G1744 and triangular lift G1745."""
from fractions import Fraction as F
from collections import defaultdict
from math import comb
from germ45 import coeff

def pi(m,n,j,i):
    c=F(1)
    while j>=m:
        j-=m
        c*=F(n*(j+1),m*(i+1))
        i+=n
    if j==m-1 or i%n==n-1:return None,F(0)
    return (j,i),c

def annihilation(m,n):
    for a in range(2*m+2):
        for b in range(2*n+2):
            h=defaultdict(F)
            if b:
                u,c=pi(m,n,a+m-1,b-1)
                h[u]+=m*b*c
            if a:
                u,c=pi(m,n,a-1,b+n-1)
                h[u]-=n*a*c
            assert not any(h.values())
    print('projected monomials',m,n,(2*m+2)*(2*n+2))

def lift(d,K,n,L):
    # phi = y^d (1+2y); H=h*(1+2y)^(-K). No analytic limit is taken.
    assert n>2*d and (d*K+1)%n==0
    gap=n-2*d
    h=[F(1)]
    def neg(b,j):
        if b==0:return int(j==0)
        return (-2)**j*comb(b+j-1,j)
    for p in range(1,L+1):
        s=F(0)
        for k in range(1,min(K//2,p//gap)+1):
            j=p-k*gap
            s+=comb(K,2*k)*coeff(k,d*(K-2*k)+j,n)*sum(
                h[i]*neg(2*k,j-i) for i in range(j+1))
        h.append(-s)
    H=[sum(h[i]*neg(K,j-i) for i in range(j+1)) for j in range(L+1)]
    # Multiply ordinary polynomial coefficients of (w-phi)^K * H, then reduce.
    rem=defaultdict(F)
    for j in range(K+1):
        for l in range(L+1):
            t=sum(H[l-b]*comb(K-j,b)*2**b for b in range(min(K-j,l)+1))
            c=comb(K,j)*(-1)**(K-j)*t
            u,b=pi(2,n,j,d*(K-j)+l)
            if b and u[1]<=d*K+L:rem[u]+=b*c
    assert H[0]==1 and not any(rem.values())
    print('curve d K n cutoff',d,K,n,L,'H[0..2]',*H[:3])

if __name__=='__main__':
    for m,n in ((2,7),(3,8),(5,12),(8,25)):
        annihilation(m,n)
    for d,K,n in ((1,5,3),(2,45,7),(2,45,13),(3,45,8),(5,57,11)):
        lift(d,K,n,27)
