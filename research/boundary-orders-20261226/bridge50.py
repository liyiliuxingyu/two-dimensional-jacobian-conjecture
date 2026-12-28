"""Symbolic checks of the changes of coordinates and polynomial relations."""
from math import comb
import sympy as S
from flint import fmpz_poly as ZP
t,a,b,c,h,del0,th,z,e,l,r,s,y,eta,x=S.symbols("t a b c h d th z e l r s y eta x")
# G2184 exact leading term by antiderivative, with arbitrary lower monomials
for N,n,k in [(4,1,1),(5,2,2),(6,3,3),(7,4,1),(8,5,4)]:
    R=x**(N-k)*3+x+1
    Phi=S.cancel(t**N*R.subs(x,1/t))
    for w in [-Phi,-Phi+t**(N-1)*z]:
        I=S.integrate((R+x**N*w)**n,x)
        f=S.cancel(I.subs(x,1/t))
        B=n*(N-k)+1
        q=S.cancel(t**B*f)
        assert q.is_polynomial(t,z)
        assert q.subs(t,0)==3**n*S.integrate(x**(n*(N-k))*(1-x**k)**n,(x,0,1))
print("G2184 exact highest pole and coefficient on and off Z=0: 10 cases")

# G2195 normalized affine polynomial, reduced modulo rho^2
for N in range(7,45):
    n=N-3
    # Work in Z[X][rho]/(rho^2) with rho represented by a coefficient pair.
    one=ZP([1]); X=ZP([0,1])
    lead=sum((X-one)**j*comb(N-1,j-1) for j in range(1,N+1))
    lead-=lead[0]
    first=X-one
    first-=first[0]
    assert lead==X**(N-1)*(X-one) and first==X
    idx=N*n+1
    assert (lead**(n+1))[idx]==0 and ((n+1)*first*lead**n)[idx]==n+1
print("G2195 residue, constant and first coefficients: N=7..44")

# Laurent expansion from the conjugate rational parametrization, no model claimed.
q=t-a
Q=q*(t+b)+c
G=q*q-c
assert S.cancel(a+c/(a+c/q-a)-t)==0
for d in (1,2):
    U=lambda v: v if d==1 else v*(v+a+b+h)
    assert S.cancel(U(q)-U(c/q)-(q-c/q)*(1 if d==1 else Q/q+h))==0
    assert S.cancel(Q/q-(c/q+a+b+q))==0
for N in [20,24,30]:
    # derivative with respect to b,c at zero from the unexpanded numerator
    u=S.Symbol("u")
    for k in [N,N-1]:
        L=(q-u*c/q)*(t+u*b+u*c/q)**(k-1)
        D=S.diff(L,u).subs(u,0)
        if k==N:
            V=del0*D
        else:
            V+=th*D
    P=S.Poly(S.div(*S.fraction(S.cancel(V)),t)[0],t)
    assert S.expand(P.nth(N-3)+th*(N-2)*a*b-((N-3)*th-a*del0)*c)==0
    assert S.expand(P.nth(N-4)+a*(th+a*del0)*c)==0
print("G2196, G2198 involution identities; G2202 linear terms: N=20,24,30")

# G2199 compute E from the actual rational quotient and the short jet alone.
T=ZP([0,1])
tests=0
for d in (1,2):
    for n in range(4 if d==1 else 8,27):
        N=d*(n+1)+2
        m=N-d
        for av,bv,cv,D,H in [(3,-1,5,1,3),(-1,0,12,7,1),(1,2,-4,4,-5)]:
            X=T-av
            Q=X*(T+bv)+cv
            G=X**2-cv
            P=D*Q+H*X if d==2 else ZP([1])
            A=G*P*Q*X
            B=G.derivative()*P*Q*X+G*P.derivative()*Q*X+m*G*P*Q.derivative()*X-N*G*P*Q
            J=3*d+3
            H0=(G*P*Q**m)//(X**N)
            R=H0//(T**m)
            E=T*R*B-A*(m*R+T*R.derivative())
            short=ZP([int(H0[i]) if N-J<=i<m else 0 for i in range(N+1)])
            assert A.degree()==2*d+3 and (A*T*R).degree()==J+1
            assert E==(A*short.derivative()-B*short)//T**(m-1)
            tests+=1
print("G2199 logarithmic numerator reproduced from short jets:",tests)
# G2204-2205 including case e is a ramification point
def ts(Z):
    return Z+a+c/Z
def mat(Z):
    return Z/r+b+c/(s*Z)+l/(Z-e)
D=1/r-1/s-l/(c-e*(ts(z)-a)+e**2)
assert S.cancel(mat(z)-mat(c/z)-(z-c/z)*D)==0
assert S.cancel(ts(z)-ts(c/z))==0
# ramified fiber can give a common zero of order two or three
for E,order in [(3,2),(2,3)]:
    expr=S.cancel(mat(z).subs({c:1,e:E,r:1,s:2,l:S.Rational((1-E)**2,2),
                               b:-S.Rational(3,2)-S.Rational(1-E,2)}))
    assert all(S.diff(expr,z,i).subs(z,1)==0 for i in range(order))
    assert S.diff(expr,z,order).subs(z,1)!=0
    print("G2205 common root of order",order,":",S.factor(expr))
# G2186, G2208: truncation of a family of normalized smooth inverse branches
for N in [4,5,7]:
    for j in [1,2,3,4]:
        h0=4*N+1
        u=S.Symbol("u")
        # extract nonintegral exponent via exact substitution in a truncated jet
        ss=1+u**N-2*u**(3*N)+7*u**h0
        sol=3*ss+u**N*(ss+2)+u**(2*N)*ss**2
        co=S.Poly(sol**j,u).nth(h0)
        assert co==7*j*3**j and h0-N*j>0
print("G2186, G2208 first nonintegral term in 12 test jets. No realization inferred.")
