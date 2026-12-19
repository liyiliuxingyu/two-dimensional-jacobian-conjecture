"""G188. Derive both cubics and an integral certificate using the T^1..3 jets."""
from sympy import symbols, diff, expand, Rational as Q, cancel

w,T,t = symbols("w T t")
a,b,c,d,e,f,l,m,n,o = symbols("a b c d e f l m n o")
P = (w-2)*(w+1)
D = T**2-P*T+w+1
assert cancel(D.subs({w:t+1+1/t,T:t*(t+1)})) == 0
assert cancel(t*(t+1)-P.subs(w,t+1+1/t)+1/t+1/t**2) == 0

g = w*(w+1)
F = (w+1)*(w-2)**2*T+(6+l*w+m*w**2)*T**2+(2+n*w+o*w**2)*T**3
G = w+1+(Q(3,2)+a*w+b*w**2)*T+(Q(1,2)+c*w+d*w**2)*T**2
assert expand(F.subs(w,0)-2*T*(T+1)*(T+2)) == 0
assert expand(G.subs(w,0)-(T+1)*(T+2)/2) == 0


def nabla(Z):
    return g*diff(Z,w)-diff(g,w)*Z


R = expand(diff(F,T)*nabla(G)-diff(G,T)*nabla(F)+(T-P)**2*D)
assert R.coeff(T,0) == 0
indices = [(1,1),(1,2),(2,1),(2,2),(3,2)]
eq = [2*R.coeff(T,i).coeff(w,j) for i,j in indices]
for pair,r in zip(indices,eq):
    print(pair,r)
assert sum(u*v for u,v in zip([-21,14,6,-8,4],eq)) == -12
print("G188 obstruction -12")
