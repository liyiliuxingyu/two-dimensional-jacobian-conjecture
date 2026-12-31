"""Eliminate the coefficients of the original unshifted Jacobian directly."""
import sympy as sp
w,r0,r1=sp.symbols("w r0 r1")
C=1+15*w+72*w**2+144*w**3
A=w*C
h=w*(1+60*w+768*w**2+4608*w**3+13824*w**4+18432*w**5)
der=lambda g:sp.diff(g,w)
R=r0+r1*w
D=sp.expand(w**2*(der(C)*R-C*der(R)/2))
r=sp.div(w**2*R-3*h*D,A,w)
assert r[1]==0
r=r[0]
assert sp.expand(2*der(A)*r-6*der(D)*h-2*A*der(r)+2*D*der(h))==0
kk=sp.symbols("k0:9")
gg=sp.symbols("g1:7")
k=sum(a*w**i for i,a in enumerate(kk))
G=sum(a*w**(i+1) for i,a in enumerate(gg))
P=sp.Poly(der(A)*k-4*der(D)*r+3*der(G)*h-2*A*der(k)+2*D*der(r)+4,w)
H=sp.Poly(A*G-D**2,w)
E=P.all_coeffs()+[H.nth(i) for i in range(7,11)]
unknown=kk+gg
M,F=sp.linear_eq_to_matrix(E,unknown)
ind=M.T.rref()[1]
print("linear",M.shape,len(ind),ind,M[list(ind),:].det() if len(ind)==len(unknown) else "")

assert len(ind)==15
sol=M[list(ind),:].inv()*F[list(ind),:]
assert (M*sol-F).applyfunc(sp.expand).is_zero_matrix
k,G=[sp.expand(f.subs(dict(zip(unknown,sol)))) for f in (k,G)]
N=sp.expand(-der(D)*k+r*der(G)+D*der(k))
ell,rem=sp.div(N,A,w)
eq=sp.Poly(sp.expand(rem*2880),w)
assert eq.nth(0)==0 and eq.degree()==3
assert sp.expand(eq.nth(3)-9000*r1**2*(11*r1-36*r0))==0
L=[sp.factor(eq.nth(i).subs(r0,sp.Rational(11,36)*r1)) for i in (1,2)]
print("remainders",sp.factor(eq.nth(3)),*L)
assert sp.gcd(*L)==sp.Poly(r1,r1).as_expr() or sp.gcd(*L).as_poly(r1).monic()==sp.Poly(r1,r1,domain=sp.QQ)
# Row X^0, after removing its constant term and clearing a unit at zero.
numer=sp.expand(A*der(G)*k+2*D*N)
value=numer.coeff(w,1)
E=sp.Poly(sp.cancel((numer-value*A)*C**3/w),w)
assert E.nth(0)==0
r=sp.Poly(r,w).as_expr()
X=sp.Symbol("X")
P=A*X**2-2*D*X+G
U=h*X**3+r*X**2+k*X
J=sp.expand(A*(der(P)*sp.diff(U,X)-sp.diff(P,X)*der(U)-w*X**4+4*X**2-value)
            -sp.diff(P,X)*N)
assert sp.expand(J-numer+value*A)==0
for i in range(1,4):
    F=sp.Poly(E.nth(i),r0,r1,domain=sp.QQ).clear_denoms(convert=True)[1].primitive()[1]
    print(f"E{i}",F.as_expr())
