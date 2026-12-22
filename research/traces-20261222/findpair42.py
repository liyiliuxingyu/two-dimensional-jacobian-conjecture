"""Optional discovery of the rational and quadratic tables. Proof uses
parabola42.py and mixed42.py, without any uniqueness assumption from this search.
"""
from flint import fmpz_mat
import sympy as s
l=19
def full(x,p):
    k=[1,0,x[0]]+list(x)
    u=[1,0];h=[1,0]
    for n in range(2,9):
        u.append(-sum(k[j]*u[n-j]*(l+6*n-5*j) for j in range(2,min(n,5)+1))*pow(l+6*n,-1,p)%p)
        h.append(-sum(u[j]*h[n-j]*(n+j) for j in range(2,n+1))*pow(n,-1,p)%p)
    d=[sum((l-3*i+4*j)*k[j]*h[i-j] for j in range(max(0,i-8),min(i,5)+1))*pow(l,-1,p)%p for i in range(13)]
    return [sum((2*i-5*j)*d[i-j]*h[j] for j in range(max(0,i-12),min(i,8)+1))%p for i in range(9,19)]
def lift(x,p,n):
    m=len(x)
    q=p
    while q.bit_length()<n:
        def diff(k):
            y=x[:];y[k]+=q
            return [(a-b)//q%q for a,b in zip(f(y,q*q),f(x,q*q))]
        M=s.Matrix([diff(k) for k in range(m)]).T
        a=pow(int(M.det()),-1,q)
        v=s.Matrix([w//q for w in f(x,q*q)])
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
p=23
def f(x,q):return full(x,q)[:3]
x,q=lift([6,6,16],p,280)
a=[s.Rational(int(r[0]),-int(r[1])) for y in x for r in [rel([1,y],q)]]
print(a)
k=[1,0,a[0]]+a
u=[1,0];h=[1,0]
for n in range(2,9):
    u.append(-sum(k[j]*u[n-j]*(l+6*n-5*j) for j in range(2,min(n,5)+1))/(l+6*n))
    h.append(-sum(u[j]*h[n-j]*(n+j) for j in range(2,n+1))/n)
d=[sum((l-3*i+4*j)*k[j]*h[i-j] for j in range(max(0,i-8),min(i,5)+1))*s.Rational(1,l) for i in range(13)]
print("H,D after multiplying the weight-j coefficients by 74^j")
for v in h,d:print([e*74**i for i,e in enumerate(v)])
# Use the sparse remainder k from G1499.
a,b,c,x=s.symbols("a b c x")
# w is called x here, a is the coefficient k_1 set to 1 in the search.
k=[1,a,b,c]
h=[1]
u=[1]
for n in range(1,6):
    u.append(s.expand(-sum(k[j]*u[n-j]*(13+6*n-5*j) for j in range(1,min(n,3)+1))/(13+6*n)))
    h.append(s.expand(-sum(u[j]*h[n-j]*(n+j) for j in range(1,n+1))/n))
d=[s.expand(sum((13-3*i+4*j)*k[j]*h[i-j] for j in range(max(0,i-5),min(i,3)+1))*s.Rational(1,13)) for i in range(9)]
H=sum(e*x**(6-i) for i,e in enumerate(h))
D=sum(e*x**(9-i) for i,e in enumerate(d))
wr=s.Poly(s.expand(2*D.diff(x)*H-3*D*H.diff(x)),x)
f=[s.together(z).as_numer_denom()[0] for z in wr.all_coeffs()[:-2] if z!=0]
print(s.groebner([v.subs(a,1) for v in f],c,b))
