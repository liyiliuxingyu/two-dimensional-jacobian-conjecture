"""Formal Laurent coefficient matrix for the square-root obstruction."""
from math import gcd
from flint import nmod_poly, nmod_mat, fmpz

p=1000003
assert fmpz(p).is_prime()
u=nmod_poly([0,1],p)
W=1+u**2

def audit(j,z):
    s=j+z
    N=2*s
    t=2*z+1-j//2
    assert 2*j-1<=z and j%2==0
    assert 0<t<N and (5*j-2)%s
    # c=-1, w=b^4+b^2, A=w^(2j)+w, B=w^z, F=w^t.
    # G = b^(-4N) V(w,2/b), polynomial in u=1/b, constant 1.
    G=(W**(2*j)+u**(8*j-4)*W)*(W**z-2*u**(1+4*z))**2 + u**(4*(N-t))*W**t
    assert G[0]==1 and G.degree()<=4*N
    coeff=[(i,int(G[i])) for i in range(1,4*N+1) if G[i]]
    rows=12*s-4
    R=list(range(-(rows//4),0))+list(range(1,N))
    assert max(4*N+rows,N)<p
    inv=[0]+[pow(i,-1,p) for i in range(1,4*N+rows+1)]
    def column(r):
        # Compute u^(4r)*T^r by G*F'=r/N*G'*F. No division by u.
        h=(r*inv[N]+1)%p
        L=rows+4*r
        a=[1]
        for n in range(1,L+1):
            v=0
            for i,g in coeff:
                if i>n:break
                v+=((h*i-n)%p)*g*a[n-i]
            a.append(v*inv[n]%p)
        return [a[i+4*r] if i+4*r>=0 else 0 for i in range(1,rows+1)]
    assert not any(column(N)) and not any(column(0))
    M=nmod_mat([column(r) for r in R],p)
    rank=M.rank()
    assert rank==len(R)
    print("j z t",j,z,t,"g",gcd(s,5*j-2),"outer cycles",gcd(t,4*N),
          "matrix",len(R),rows,"rank",rank)

print("reduction prime",p,"test V only")
for j,z in [(2,3),(4,7),(4,8),(6,11),(8,15),(4,16)]:
    audit(j,z)
