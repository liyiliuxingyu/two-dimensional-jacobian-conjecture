"""G164. Polynomial identities and rational inequality certificates."""
from sympy import symbols, Poly, expand, QQ

w, r, A, B, N, K, T, P = symbols("w r A B N K T P")
X = A+B
U = N+r*w**2+K+A*B
dx, du = B+2*T, K+A*B+2*P
G = -3*U**2+2*U*du+2*U*X*dx-3*w*U+X**3*dx+X**2*du+2*w*X*dx+2*w*du-r*w**3
odd = w*N + (A**2+B**2)*K
even = N**2 + K**2 + w*K + w*B*A + B**4 + r**2*w**4
variables = [w,r,A,B,N,K,T,P]
error = Poly(expand(G-odd-even),*variables)
def weight(monomial, profile):
    return sum(i*j for i,j in zip(monomial,profile))

for m,c in error.terms():
    assert c%2==0
    assert weight(m,[0,0,1,1,2,2,1,2]) <= 4

# At p = 1/8, measure orders in eighths and split theta X into
# B + 2T. Only 2*A**3*T can have order exactly 4 in the error.
def v2(c):
    n=abs(int(c))
    assert n
    return (n&-n).bit_length()-1
low = {m:c for m,c in error.terms() if
       weight(m,[0,2,-1,5,2,4,-1,2])+8*v2(c) <= 4}
assert low == {(0,0,3,0,0,0,1,0):2}
print("G164b-c parity errors",len(error.terms()),"boundary term",2*A**3*T)

# Affine comparisons at the crossover, no finite cutoff on the indices.
d,j,u,b,k,i=symbols("d j u b k i")
gap = j-d+2*u-2*b+k
pure_slack = 3*j-1-d+8*u+3*k-8*b
mixed_slack = 8*u+3*k-8*b-8*j
assert expand(4*gap-(j-3*d+1+k)-pure_slack)==0
assert expand((4*gap-(4+k)-mixed_slack).subs(d,3*j-1))==0
assert expand(pure_slack.subs({j:3*d+3,k:0,b:d+1+u}))==0
assert expand(mixed_slack.subs({k:0,b:u-j}))==0
print("G164f both degree-gap identities checked")

p,p0,v,v0,q,vc,beta,betac,S=symbols("p p0 v v0 q vc beta betac S")
# Verify the lower bound for v by linear-combination identities.
assert expand((10*v-6*v0)-(
    (4*p0-S-10*(v0-v)) + (S+4*p/3)
    + 4*(3*p0-p)/3 + 4*(v0-2*p0)))==0
assert expand((3*v-2*vc)-((betac-3*(vc-v)-beta)+beta+(vc-betac)))==0
assert expand((1-2*p-2*v)-(
    (1-2*p-2*(i-QQ(1,2))*v+QQ(4,5)*(i-QQ(3,2))*q)
    +2*(i-QQ(3,2))*(v-QQ(2,5)*q)))==0
print("G164b,e,g rational identities and 2/5 bound checked")

# G167a-b: shifted K in (160f), including all mod 2 terms.
g = symbols("g")
V = N+K+A*B+g*B
dV = K+A*B+g*B+2*P
G1 = (G.subs(K,K+g*B)+g*(2*X*r*w**2+3*X*V)
      +g**2*(-X*dx+3*V-dV))
odd1 = odd+g*(A*K+B**3+B*N)
even1 = even+g*(A*N+B*K+A*B**2+w*B)+g*g*(N+B**2)
resid = Poly(G1-odd1-even1,*variables,g)
for mon,coef in resid.terms():
    assert coef%2==0 and weight(mon,[0,0,1,1,2,2,1,2,1])<=4
    if mon[-1]:
        assert (weight(mon,[0,2,-1,5,2,4,-1,2,3])+8*v2(coef))>4
print("G167a-b perturbation expansion checked",len(resid.terms()),"terms")

# G167d: discard r and X_even-1, both strictly above order 1.
# b = (theta B-B)/2, P = theta C/2, Q = (theta H-H)/2.
C,H,b,Q,delta=symbols("C H b Q delta")
X = 1+B
dx = B+2*b
S = C+H
ds = 2*P+H+2*Q
F = (-3*S*S+S*(2*ds-2*X*dx+delta*w+6*X**2-3*X)
     -X**2*ds+X**3*dx-2*delta*w*X**2-3*X**4+3*X**3)
F1 = expand((F-F.subs({w:-w,B:-B,H:-H,b:-b,Q:-Q}))/2)
F0 = expand(F-F1)
vars2 = [w,B,b,C,H,P,Q,delta]
for mon,coef in Poly(F0-C-B*H,*vars2).terms():
    assert 2*v2(coef)+sum(mon[3:])>=2
test = B*(C*C+H*H)+delta*w*(C+B*H)+2*(B+b)*(1+B**4)
for mon,coef in Poly(F1+B*F0-test,*vars2).terms():
    assert 2*v2(coef)+sum(mon[3:])>=3
print("G167d parity and weighted error checked")
