"""G1259–1268. Algebraic identities over Q, including the exceptional map."""
import sympy as s

w,p,q,a,b,c,d,l,x,y,x0,r0,k,z,u,v=s.symbols("w p q a b c d l x y x0 r0 k z u v")
B=w**3+3*p*w+2*q
assert s.expand(s.discriminant(B,w)+108*(p**3+q**2))==0
D=(-l**2+a*u+c*u**2)**3+(l**3+b*u+d*u**2)**2
bc=s.solve(s.expand(D).coeff(u,1),b)[0]
dc=s.solve(s.expand(D.subs(b,bc)).coeff(u,2),d)[0]
assert s.cancel(bc+3*l*a/2)==0
assert s.cancel(dc-3*a**2/(8*l)+3*l*c/2)==0
print("discriminant, double line",bc,dc)
# W = c*tau + d*tau^2, t=tau^3.
t=s.Symbol("t")
R=s.resultant(u**3-t,w-c*u-d*u**2,u)
assert s.expand(R-w**3+3*c*d*t*w+c**3*t+d**3*t**2)==0
print("Kummer polynomial",R)
def graph(X,Y):
    return r0-1/(k*(X-x0)**2*Y), k*(X-x0)**3*Y**2
r,h=graph(x,y)
assert s.cancel(r.diff(x)*h.diff(y)-r.diff(y)*h.diff(x))==1
xstar=(x0+r0)/2
ystar=1/(k*(xstar-x0)**3)
assert all(s.cancel(one-two)==0 for one,two in zip(graph(xstar,ystar),(xstar,ystar)))
r2,h2=graph(r,h)
assert s.cancel(r2.subs(r0,x0)+x-2*x0)==0
assert s.cancel(h2.subs(r0,x0)+y)==0
print("fixed point away from pole, Jacobian one, square at equal centers")
