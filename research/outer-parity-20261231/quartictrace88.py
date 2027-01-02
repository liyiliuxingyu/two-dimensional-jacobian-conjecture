"""Two computations of the four necessary conditions for the six-node model."""
from sympy import symbols, Poly, QQ, factor, resultant, gcd, expand, Rational
a,b,d = symbols('a b d')
N=7
def mul(f,g):
    return [sum(f[i]*g[k-i] for i in range(max(0,k+1-len(g)),min(k+1,len(f)))) for k in range(N+1)]
def inv(f):
    h=[Rational(1,f[0])]
    for i in range(1,N+1):
        h.append(-h[0]*sum(f[j]*h[i-j] for j in range(1,min(len(f),i+1))))
    return h
L=[1,-8,13]
w=[1,0,-30,-16]
j=[4,0,-60,-16]
D=[1]
# D represents the inverse square root through order 7.
for i in range(1,N+1):
    D.append((-(2*i-1)*a*D[i-1]-2*(i-1)*b*D[i-2])/(2*i))
g=mul(w,inv(mul(L,j)))
m=mul([1,-4],g)
H=mul(D,g)
C=[4*d-1]
for k in (1,2):
    C.append((-(m[k]+mul(C,H)[k])*4).expand())
equations=[(x+y).expand() for x,y in zip(m,mul(C,H))]
for k in range(4,N+1,4):
    s=[1]
    for i in range(k//4):s=mul(s,inv(w))
    for u in range(N,k-1,-1):
        if s[u-k]:equations[u]=(equations[u]-s[u-k]*equations[k]).expand()
def norm(x):
    return Poly(x,a,b,d,domain=QQ).clear_denoms()[1].primitive()[1].as_expr()
F={i:norm(equations[i]) for i in range(3,N+1) if i%4}

# Second calculation: clear W and square the exact leading equation.
# j = 4w - X*w', hence log(S)' / log(z)' = j*(d/w+k*X^4/w^2).
X,k=symbols('X k')
def poly(v):
    return sum(z*X**i for i,z in enumerate(v))
p=poly(w)
E=poly(L)*poly(j)*(d*p+k*X**4)-(1-4*X)*p**2
resid=expand((1+a*X+b*X**2)*E**2-poly(C)**2*p**4)
A=[resid.coeff(X,i) for i in range(8)]
assert A[:3]==[0,0,0]
# Solve for k after dividing the original expression by the unit L*j*sqrt(D)/w.
# Only the zero classes of lower equations are needed in this second test.
g4=equations[:]  # the fourth equation was removed above
k0=expand(m[4]+mul(C,H)[4])
e=poly(g4)-g4[0]
t0=Poly(E.subs(k,k0)+poly(L)*poly(j)*p*e,X)
t1=sum(t0.nth(i)*X**i for i in range(8))
corrected=expand(t1**2*(1+a*X+b*X**2)-poly(C)**2*p**4)
assert all(corrected.coeff(X,i)==0 for i in range(8))
assert A[3]!=0
print("orders 0..7: logarithmic and squared equations agree")
print("conditions and b-degrees",[(i,Poly(e,b).degree()) for i,e in F.items()])
print("first",F[3])
G={i:resultant(F[3],F[i],b) for i in (5,6,7)}
print("degrees in a", [Poly(v,a).degree() for v in G.values()])
R=[Poly(resultant(G[5],G[i],a),d,domain=QQ) for i in (6,7)]
print("degrees in d", [v.degree() for v in R])
z=gcd(*R).monic()
expected=Poly(d**15*(4*d-1)**9*(332*d-55)**6,d,domain=QQ).monic()
assert z==expected
print("gcd over QQ up to scalar",factor(z.as_expr()*z.clear_denoms()[0]))
