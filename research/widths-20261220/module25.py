"""G481--483. Formal obstruction and polynomial construction for two powers."""
import sys
from sympy import (Add, symbols, Matrix, Rational as R, expand, Poly,
                   diff, binomial)

u,t,x=symbols("u t x")

def normal_form(expr,Q,N):
    # Reduction in the vector-space quotient by D, not an ideal reduction.
    ans=0
    for (i,j),a in Poly(expr,u,t).terms():
        while i>=Q-1:
            a*=R(N*(i-Q+1),Q*(j+1))
            i,j=i-Q,j+N
        if a and (j+1)%N:
            ans+=a*u**i*t**j
    return expand(ans)

def preimage(expr,Q,N):
    terms=[]
    residual=0
    for (i,j),a in Poly(expr,u,t).terms():
        while i>=Q-1:
            v=a/(Q*(j+1))
            terms.append(v*u**(i-Q+1)*t**(j+1))
            a=v*N*(i-Q+1)
            i,j=i-Q,j+N
        if a:
            residual+=a*u**i*t**j
    for (i,j),a in Poly(expand(residual),u,t).terms():
        if not a:
            continue
        assert (j+1)%N==0
        while a:
            v=-a/(N*(i+1))
            terms.append(v*u**(i+1)*t**(j+1-N))
            a=-v*Q*(j+1-N)
            i,j=i+Q,j-N
    return expand(Add(*terms))

def D(V,Q,N):
    return expand(Q*u**(Q-1)*diff(V,t)-N*t**(N-1)*diff(V,u))

def columns(A,g,N,tail=1):
    assert (A*g+1)%N==0 and N>2*g
    H=(u+t**g*tail)**A
    C=Matrix.zeros(N-1,N)
    for i in range(N):
        r=Poly(normal_form(H*t**i,2,N),t)
        for (l,),v in r.terms():
            if not v:
                continue
            n,j=divmod(l-A*g,N)
            assert n>=0 and 1<=j<=N-1
            a=v
            for h in range(n):
                L=A*g+j+h*N+1
                a*=R(2*L,2*L+N)
            C[j-1,i]+=a*x**n
    return C

def example(A,g,N,tail=1):
    C=columns(A,g,N,tail)
    B=C[:,1:]
    b=C[:,0]
    B0=B.subs(x,0)
    assert B0.is_lower and all(B0[i,i]==1 for i in range(N-1))
    det=B.det(method="domain-ge")
    # Cramer's rule over the exact polynomial ring.
    minors=[]
    for i in range(B.cols):
        Bi=B.copy()
        Bi[:,i]=b
        minors.append(Bi.det(method="domain-ge"))
    w=Matrix(minors)
    if "--inverse" in sys.argv:
        from sympy import cancel
        assert all(cancel(h)==0 for h in B.inv(method="DM")*b*det-w)
    assert all(v.is_polynomial(x) for v in w)
    assert (B*w-b*det).applyfunc(expand).is_zero_matrix
    U=u**2+t**N
    W=expand((det-sum(c*t**(i+1) for i,c in enumerate(w))).subs(x,U))
    assert W.subs({t:0,u:0})==1
    expr=expand((u+t**g*tail)**A*W)
    assert normal_form(expr,2,N)==0
    V=preimage(expr,2,N)
    assert D(V,2,N)==expr
    print((A,g,N,str(tail)),"degrees(det,W,V)",(Poly(det,x).degree(),
          Poly(W,u,t).total_degree(),Poly(V,u,t).total_degree()))
    if tail==1:
        assert normal_form((u+t**g)**A,2,N)!=0 or A<2
        nu=(A*g+1)//N
        if nu>=2 and g>=2:
            P=2*nu-1
            H=Poly(V.subs(u,-t**g),t)
            assert H.terms()[-1][0]==(P*g,)
            h=(A-1)*g+1
            c=H.nth(P*g)
            approx=sum(binomial(R(P,2),j)*t**(j*(N-2*g))
                       for j in range(nu+1))
            residual=Poly(H.as_expr()-c*t**(P*g)*approx,t)
            assert residual.terms()[-1][0]==(h,)
            print("  sequence",(2*g,P*g,h),"second coefficient",residual.nth(h))
    return U,V,W

if __name__=="__main__":
    checks=0
    for Q in range(2,6):
        for N in range(Q+1,Q+6):
            for i in range(2*Q+1):
                for j in (0,1,N-1,N,N+1):
                    a=D(u**i*t**j,Q,N)
                    assert normal_form(a,Q,N)==0
                    assert D(preimage(a,Q,N),Q,N)==a
                    checks+=1
    print("normal form and right inverse checks",checks)
    for params in [(5,3,8),(7,3,11),(8,4,11),(5,5,13),(4,2,9,1+2*t)]:
        example(*params)
