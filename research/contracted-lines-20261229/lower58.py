"""G3229--3236. Finite diagnostics and exact symbolic identities."""
import sympy as s
from itertools import product

assert __debug__
t,n,k,l,r,u,v,a,b,h,e,x,y,d,p,q=s.symbols("t n k l r u v a b h e x y d p q")
A,B,G=s.symbols("A B G",cls=s.Function)
W=lambda f,g:s.diff(f,t)*g-f*s.diff(g,t)
assert s.simplify(W(A(t)*G(t),B(t)*G(t))-G(t)**2*W(A(t),B(t)))==0
assert s.simplify(W(A(t),B(t))-s.diff(A(t)/B(t),t)*B(t)**2)==0
print("G3229--3230: exact order identities for the local ratio")
first=second=0
for U,V in product(range(1,10),repeat=2):
    for i,j in product(range(8),repeat=2):
        if i+j==0 or U*i>V*j:
            continue
        for C,D in product(range(1,14),repeat=2):
            if V*C+U*D>U*V:
                assert C*i+D*j>U*i
                first+=1
            if U*D>V*(C+U):
                assert D*j>(C+U)*i
                second+=1
print("G3231: finite nonnegative directions, mixed / opposite",first,second)
D=n*G(t)-t*s.diff(G(t),t)
f=s.diff(G(t),t)/(t**(n-1)*D)
g=-n/D
z=s.symbols("z")
# Treat T^n as an independent value, with logarithmic derivative n/T.
F=t*s.diff(G(t),t)/(z*D)
assert s.cancel(1+F*z+g*G(t))==0
assert s.cancel(n*F*z/t+g*s.diff(G(t),t))==0
for m in range(2,16):
    assert s.cancel((f-F.subs(z,t**m)).subs(n,m))==0
    assert s.simplify(W(t**m,G(t))-t**(m-1)*D.subs(n,m))==0
for E in [s.Matrix([[u-a,-b],[-a,v-b]]),s.Matrix([[r+u,-b],[r,v-b]])]:
    assert s.simplify(E*(-E.adjugate())+s.eye(2)*E.det())==s.zeros(2)
assert -s.Matrix([[u-a,-b],[-a,v-b]]).adjugate()==s.Matrix([[b-v,-b],[-a,a-u]])
assert -s.Matrix([[r+u,-b],[r,v-b]]).adjugate()==s.Matrix([[b-v,-b],[r,-r-u]])
print("G3232--3234: envelope, Wronskian and both inverse monomial systems")
ties=0
for N in range(2,29):
    for M in range(1,N):
        for s0 in range(1,18):
            B0=N*s0
            for V in (B0-M*s0,B0-M*s0+1,B0-1):
                if not 0<V<B0:
                    continue
                for contact in range(1,21):
                    levels=(N*contact,V+M*contact,B0)
                    if levels.count(min(levels))<2:
                        continue
                    assert contact==s0
                    assert all(V-B0+K*s0>=0 for K in range(M,N+1))
                    ties+=1
print("G3235--3236: endpoint, near-endpoint and interior ties",ties)
# k is the exponent of U; remove P^r Q^b after rescaling U and V.
assert s.cancel(r+(n-k)*r/n-r-r*(n-k)/n)==0
assert s.cancel(v+k*b/n-b-(v-b+b*k/n))==0
assert s.cancel(r+(n-k)*r/n-r-r*k/n)!=0
P,Q,U0,V0=s.symbols("P Q U0 V0")
trials=0
for N in range(2,12):
    for K in range(1,N+1):
        for R,S in [(0,2),(1,1),(2,3)]:
            M=P**(N*R)*Q**(N*S-1)
            initial=M*(Q**S*U0)**K*(P**R*V0)**(N-K)
            reduced=P**(R*(N-K))*Q**(K*S-1)*U0**K*V0**(N-K)
            assert s.expand(initial-P**(N*R)*Q**(N*S)*reduced)==0
            trials+=1
print("G3236: reject r*k/n; direct checks of r*(n-k)/n",trials)
