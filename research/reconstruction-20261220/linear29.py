"""G576--578. Exact Laurent solver for a quadratic first coordinate."""
import sympy as S
w,Q,L,u=S.symbols("w Q L u")

def expand_terms(P):
    out={}
    for term in S.Add.make_args(S.expand(P)):
        k=int(term.as_powers_dict().get(w,0))
        c=S.cancel(term/w**k)
        assert not c.has(w)
        out[k]=out.get(k,0)+c
    return {k:S.expand(c) for k,c in out.items() if S.expand(c)!=0}

def jacobian(U,V):
    return S.expand(U.diff(w)*V.diff(Q)-U.diff(Q)*V.diff(w))

def solve(B,F,J):
    B,F,J=map(S.sympify,(B,F,J))
    U=w*Q**2+2*B*Q+F
    G=S.expand(F-B**2/w)
    H=S.Poly(S.expand(J.subs(Q,L-B/w)),L)
    n=max(1,int(H.degree())) if H else 1
    odd=next_v=S.Integer(0)
    for j in range(2*(n//2)-1,0,-2):
        target=S.expand(H.nth(j+1)-(j+2)*G.diff(w)*next_v)
        v=sum((c*w**k/(j-2*k) for k,c in expand_terms(target).items()),S.Integer(0))
        assert S.expand(j*v-2*w*v.diff(w)-target)==0
        odd+=v*L**j
        next_v=v
    error=S.expand(H.nth(0)-G.diff(w)*next_v)
    S0=sum(H.nth(2*i+1)*(u-G)**i/w**(i+1) for i in range((n+1)//2))
    pieces=expand_terms(S0)
    residue=pieces.pop(-1,0)
    if error or residue:return error,residue,None
    W=sum((-c*w**(k+1)/(2*(k+1)) for k,c in pieces.items()),S.Integer(0))
    V=S.expand(odd.subs(L,Q+B/w)+W.subs(u,U))
    assert V.is_polynomial(w,Q)
    assert jacobian(U,V)==J.expand()
    return error,residue,V

def known_solutions():
    count=0
    for B in (0,w,2*w**2-1,1-w+w**2):
        for F in (0,w**2,w**3-2*w):
            U=w*Q**2+2*B*Q+F
            for V in (S.Integer(0),Q,w,Q**5+w*Q**2+w**3,w*Q**6+U**2,3*U**3):
                e,s,P=solve(B,F,jacobian(U,V))
                assert e==s==0 and P is not None
                assert solve(B,F,jacobian(U,V+U**2))[2]==P
                count+=1
    print("Reconstructed polynomial targets and kernel checks",count)
    assert solve(0,0,Q)==(0,1,None)
    assert solve(0,0,1)==(1,0,None)
    print("Separate failure of each of the two conditions verified")

def further():
    count=0
    for n in (2,3,4):
        for c in (0,-1,1):
            B=w**n+c
            b=-2*c
            D=-c*c-w+3*w**2+w**(2*n)
            theta=lambda p:w*p.diff(w)
            num=6*B**2+3*b*B-w-3*D+2*theta(D)
            F=S.integrate(S.expand(num/(3*w**2)+(B**2/w).diff(w)),w)
            assert F.is_polynomial(w)
            J=w*Q**4-b*Q**3-Q**2+b*Q-1
            E=S.expand(3*D**2-theta(D**2)-(6*B**2+3*b*B-w)*D+
                       3*(B**4+b*B**3-w*B**2-b*w**2*B-w**3))
            err,res,V=solve(B,F,J)
            assert S.expand(3*w**3*err-E)==0 and res==0 and V is None
            err,res,V=solve(B,F,J-S.expand(E/(3*w**3)))
            assert V is not None and err==res==0
            count+=1
    print("Cubic and corrected right sides",count)

if __name__=="__main__":
    known_solutions()
    further()
