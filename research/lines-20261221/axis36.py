"""Symbolic checks for the axis resultant, bounds and a split germ."""
import sympy as S

p,q,k,u,h,r,L=S.symbols("p q k u h r L")
c=(k+1)/u
B=k+1
d=u*L+k*r
mu=L/d
delta=(c-mu)/k
tau=L+c*r
sigma=((c-1)*d-tau)/L
assert S.cancel(u*delta-1-r/d)==0
prod=S.Symbol("prod")
# Use p+q=sigma and pq=prod independently.
def pair(m):
    return m**2*prod-m*sigma+1
b=c*pair(1)+delta*pair(k)+c*(sigma-1)+1
D=u*h*prod*k*mu
e=k*h-1
assert S.cancel(h*pair(B)-u*h*b-D+e+1)==0
print("finite contributions and the order D-e-1 verified")
g=(2*k-9)*k/(k-2)
assert S.cancel(g-(2*k-5-10/(k-2)))==0
assert S.expand((k-1)*2*(k+1)-2*(k-4)*k+1)==8*k-1
print("specialization u=M=q=2 verified")

v,s=S.symbols("v s")
A=v**3+s*v
B=S.cancel(-A**4/(4*v**4)+4*A**3/v+3*A**2*v**2-4*A*v**5/5+v**8/8)
assert S.denom(B).is_Integer
Av,Bv=A.diff(v),B.diff(v)
assert S.expand(A.diff(s)*Bv-Av*B.diff(s))==s**4
R=S.resultant(Av,Bv,v)
assert S.Poly(R,s).monoms()==[(7,)]
print("split germ on axis",B.subs(s,0),"resultant",R)
assert S.expand(A.subs(s,-3*v**2))==-2*v**3
print("critical parametrization s=-3v^2, A=-2v^3")
