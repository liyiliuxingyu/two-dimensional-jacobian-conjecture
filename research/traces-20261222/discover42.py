"""Optional discovery path; the proof checks the resulting data separately.
Lift the given F_23 point and suggest small integer relations. A lattice
basis may give the negative of a listed row or other short vectors.
"""
from flint import fmpz_mat
import sympy as sp
p=23
x=[20,18,0,14,0,19,4]
def f(x,n):
    h=[1]+x
    d=[1]
    def g(i):
        return sum((1+2*i-5*j)*h[j]*d[i-j] for j in range(max(1,i-10),min(i,7)+1))
    for i in range(1,11):
        d.append(-g(i)*pow(1+2*i,-1,n)%n)
    return [g(i)%n for i in range(11,17)]+[(d[10]**2-h[7]**3)%n]
def lift(x,p,n):
    m=len(x)
    def diff(x,k):
        y=x[:];y[k]+=p
        return [(a-b)//p%p for a,b in zip(f(y,p*p),f(x,p*p))]
    M=sp.Matrix([diff(x,k) for k in range(m)]).T
    print('Jacobian determinant mod p',M.det()%p)
    T=[[int(b) for b in r] for r in M.inv_mod(p).tolist()]
    q=p
    for i in range(n-1):
        v=f(x,q*p)
        assert all(y%q==0 for y in v)
        x=[(a-q*sum(b*(y//q) for b,y in zip(r,v)))%(q*p) for a,r in zip(x,T)]
        q*=p
    assert not any(f(x,q))
    return x,q
def rel(ys,q):
    m=len(ys)
    assert ys[0]==1
    A=fmpz_mat([[q]+[0]*(m-1)]+[[-ys[i]%q]+[int(k==i) for k in range(1,m)] for i in range(1,m)])
    r=list(map(int,A.lll().tolist()[0]))
    assert sum(c*b for c,b in zip(r,ys))%q==0
    return r
x,q=lift(x,p,280)
a=[pow(x[0],i,q) for i in range(6)]
for i in range(2,7):
    z=rel(a[:i],q)
    print(i,max(len(str(abs(t))) for t in z),z if i==6 or max(map(abs,z))<10**34 else '')
for y in x[1:]:
    print(rel(a[:5]+[y],q))
