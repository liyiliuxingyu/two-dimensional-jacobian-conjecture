"""Check the divided differences of G121p over Q(a,c6)."""
import sympy as sp

if not __debug__:
    raise RuntimeError("enable assertions")

s,a,t=sp.symbols("s a t")
Q=[0,1]
for i in range(2,11):
    Q.append(sp.expand(s*Q[-1]-(s**2+a+1/s)*Q[-2]/2))
c=sp.symbols("c:10")
indices=[1,2,3,5,6,7,9]
R=sp.expand(Q[10]+sum(c[i]*Q[i] for i in indices))
cs=[c[i] for i in indices if i!=6]
eq=[R.coeff(s,i) for i in range(-4,2)]
A,b=sp.linear_eq_to_matrix(eq,cs)
assert A.det().is_number and A.det()!=0
sol=dict(zip(cs,A.inv()*b))
E=-t**2-2*a*t+10*a**2+4*c[6]
O=t**3+4*a*t**2-(6*a**2+4*c[6])*t-20*a**3-8*a*c[6]-1
assert sp.expand(16*R.subs(sol)-s**2*(E+s*O).subs(t,s**2))==0
assert sp.expand(O+(t+2*a)*E)==-1
print("G121p determinant",A.det(),"Bezout identity",sp.expand(O+(t+2*a)*E))
