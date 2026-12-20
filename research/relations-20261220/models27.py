"""Construct terminal polynomial pairs; distinguish self-intersection and branch."""
import sympy as sp

s,z,u,v,w=sp.symbols("s z u v w")
R=sp.Rational

def poly(f,var=z):
    return sp.Poly(sp.cancel(f),var,domain=sp.QQ)

def co(p,q,b,c):
    result=[sp.S.One,R(p,q)]
    a=R(p,q)
    for i in range(2,b+2):
        result.append(((a-i+1)*result[-1]+(2*a-i+2)*c*result[-2])/i)
    assert result.pop()==0
    return sum(x*s**i for i,x in enumerate(result))

def test(p,q,m,d,eps,c):
    a=(q*m-eps)//d
    b=(p*m-1+eps)//d
    assert a*d==q*m-eps and b*d==p*m-1+eps
    assert a in (1,2)
    P=1+s+c*s**2
    Q=co(p,q,b,c) if a==2 else sum(sp.binomial(R(p,q),i)*s**i for i in range(b+1))
    W=z**m
    F=poly(W**q*P.subs(s,z**(-d)))
    G=poly(W**p*Q.subs(s,z**(-d)))
    assert F.degree()==q*m and G.degree()==p*m
    assert F.gcd(G).degree()==0
    assert F.gcd(F.diff()).degree()==G.gcd(G.diff()).degree()==0
    assert int(F.eval(0)==0)==eps and int(G.eval(0)==0)==1-eps
    assert (q*F*G.diff()-p*G*F.diff()).degree()==0
    N=pow(p,-1,q)
    M=(p*N-1)//q
    assert (G**N).div(F**M)[0]==poly(W)
    J=sp.Poly(sp.resultant(P-u,Q-v,s),u,v)
    assert J.degree(u)==b and J.degree(v)==a
    n=max(q*i+p*j for (i,j),coef in J.terms())
    assert n*d==p*q*m
    L=sp.expand(sum(coef*u**i*v**j*w**(n-q*i-p*j) for (i,j),coef in J.terms()))
    assert sp.expand(L.subs({u:F.as_expr(),v:G.as_expr(),w:W}))==0
    assert sp.degree(L,w)==n
    if a==2:
        A=sp.Poly(J.as_expr(),v)
        discr=sp.discriminant(A.as_expr(),v)
        # The odd part is a single linear factor, even at a collision.
        odd=sp.prod(f for f,e in sp.factor_list(discr,u)[1] if e%2)
        xc=1-1/(4*c)
        assert sp.degree(odd,u)==1 and odd.subs(u,xc)==0 and xc!=0
        assert sp.diff(Q,s).subs(s,-1/(2*c))!=0
        if (p,q,m,d,c)==(7,5,3,7,R(1,5)):
            assert P.subs(s,-5)==Q.subs(s,-5)==P.subs(s,0)==Q.subs(s,0)==1
            assert sp.diff(Q,s).subs(s,-5)*sp.diff(P,s).subs(s,0)!=(
                sp.diff(Q,s).subs(s,0)*sp.diff(P,s).subs(s,-5))
            print("distinct branches at (1,1)",P,Q,"critical X",xc)
            print("discriminant up to scalar",sp.factor(discr/sp.LC(sp.Poly(discr,u))))
    print((p,q,m,d,eps),"degrees",(a,b,n),"terminal determinant",
          (q*F*G.diff()-p*G*F.diff()).LC())

test(4,3,1,2,1,R(0))
test(7,3,1,3,0,R(0))
test(7,5,3,7,1,R(1,5))
for p,q,m,delta,e in ((5,4,1,2,0),(5,3,2,3,0),(4,3,3,4,1),
                       (7,5,3,7,1),(9,4,1,2,0)):
    if (p*m-1+e)%delta or q*m-e!=2*delta or delta<=m:
        continue
    b=(p*m-1+e)//delta
    v0=sp.Symbol("c")
    constraint=sum(sp.binomial(R(p,q),b+1-i)*sp.binomial(b+1-i,i)*v0**i
                   for i in range((b+1)//2+1))
    for root in sorted(sp.ground_roots(constraint,v0)):
        if (p,q,m,root)!=(7,5,3,R(1,5)):
            test(p,q,m,delta,e,root)
print("Terminal models only; constants need not be normalized.")
