"""Optional discovery for G1470. Not used as a proof certificate.
Starting with a mod 17 solution, take Newton steps applied to five rows,
check all rows modulo each power, and suggest five integer relations.
"""
from flint import fmpz_mat
import sympy as sp
p=17
def full(x,p):
    k=[1,0,x[0]]+x
    u=[1,0];h=[1,0]
    for n in range(2,13):
        u.append(-sum(k[j]*u[n-j]*(29+6*n-5*j) for j in range(2,min(n,7)+1))*pow(29+6*n,-1,p)%p)
        h.append(-sum(u[j]*h[n-j]*(n+j) for j in range(2,n+1))*pow(n,-1,p)%p)
    d=[sum((29-3*i+4*j)*k[j]*h[i-j] for j in range(max(0,i-12),min(i,7)+1))*pow(29,-1,p)%p for i in range(19)]
    return [sum((2*i-5*j)*d[i-j]*h[j] for j in range(max(0,i-18),min(i,12)+1))%p for i in range(13,29)]
def lift(x,p,n):
    m=len(x)
    q=p
    while q.bit_length()<n:
        def diff(k):
            y=x[:];y[k]+=q
            return [(a-b)//q%q for a,b in zip(f(y,q*q),f(x,q*q))]
        M=sp.Matrix([diff(k) for k in range(m)]).T
        a=pow(int(M.det()),-1,q)
        v=sp.Matrix([w//q for w in f(x,q*q)])
        dx=M.adjugate()*v
        x=[(r-q*(a*int(t)%q))%(q*q) for r,t in zip(x,dx)]
        q=q*q
        assert not any(full(x,q))
    return x,q
def rel(ys,q):
    m=len(ys)
    assert ys[0]==1
    A=fmpz_mat([[q]+[0]*(m-1)]+[[-ys[i]%q]+[int(k==i) for k in range(1,m)] for i in range(1,m)])
    r=list(map(int,A.lll().tolist()[0]))
    assert sum(c*b for c,b in zip(r,ys))%q==0
    return r
ids=[0,1,3,5,6]
def f(x,q):
    a=full(x,q)
    return [a[i] for i in ids]
x,q=lift([5,11,7,5,2],17,8000)
a=[pow(x[0],i,q) for i in range(7)]
print(rel(a,q))
for y in x[1:]:print(rel(a[:6]+[y],q))
