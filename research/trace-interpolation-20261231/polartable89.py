"""Coefficient of the top monomial in the finite polar algebra."""
import sympy as s
t,x,y=s.symbols("t x y")
P6=x**2+s.Rational(3,64)
Q6=x**4+9*x**2/8
P8=5*x**3-450*x**2+12825*x-111375
Q8=x**5-12150*x**3+850500*x**2-22416750*x+s.Rational(422364375,2)
C6=s.Rational(27,65536)
C8=s.Rational(1660753125,4)

X,Y=x,y
C,T=s.symbols('C T')
def basis(m,P,Q,K):
    f=y**3-3*P*y-Q
    J=f.diff(y)
    G=f.diff(x)+C*J
    nxt1=s.expand(x**(m-1)+G/m)
    nxt2=T+3*P*y+Q
    from functools import lru_cache
    @lru_cache(None)
    def redmono(i,j):
        if i>=m-1:
            return red(x**(i-m+1)*y**j*nxt1)
        if j>=3:
            return red(x**i*y**(j-3)*nxt2)
        return {(i,j):s.S.One}
    def red(p):
        r={}
        for (i,j),v in s.Poly(p,x,y).terms():
            for key,c in redmono(i,j).items():
                r[key]=r.get(key,0)+c*v
        return {a:s.expand(b) for a,b in r.items() if s.expand(b)!=0}
    def lam(p):
        return red(p).get((m-2,2),s.S.Zero)
    # solve J^-1 lambda with explicit Koszul identity
    # Divide by the two partials using the weight (3,m).
    pol=s.Poly((f*f-K).expand(),x,y)
    A=0
    D=0
    while pol:
        (i,j),coeff=max(pol.terms(),key=lambda item:3*item[0][0]+m*item[0][1])
        if i>=m-1:
            r=coeff*x**(i-m+1)*y**j/(-m)
            A+=r
            pol-=s.Poly(r*f.diff(x),x,y)
        elif j>=2:
            r=coeff*x**i*y**(j-2)/3
            D+=r
            pol-=s.Poly(r*J,x,y)
        else:
            raise AssertionError((i,j,pol))
    L=D-C*A
    assert s.expand(A*f.diff(x)+D*J-f*f+K)==0
    assert not red(L*J-(T*T-K))
    return f,J,red,lam,L

d,c=s.symbols("d c")
Q=s.Rational
for m,p,q,k in [(4,P6,Q6,C6),(5,P8,Q8,C8)]:
    f,J,red,lam,L=basis(m,p,q,k)
    W=y-C*x
    crit=[lam(L*x**i*y**j) for j in range(2) for i in range(m-1)]
    expected=([-Q(1,6),0,-Q(1,32),Q(1,16),0,T/3+Q(3,128)] if m==4 else
              [-Q(1,3),-15,-720,-37125,45,2700,170100,T/3+Q(22325625,2)])
    assert crit==expected
    print(m,"critical basis",crit)
    for h in ([1] if m==4 else [1,x]):
        assert all(lam(h*p)==0 for p in [J,J*x,J*y,1,x,y])
        row=[lam(h*p) for p in [J*W**2,J*W*x,J*x*x,L]]
        print(m,h,"JWW JWX JXX L",row)
        for p in [J*W**2,J*W*x,J*x*x,L]:
            assert s.expand(lam(h*p)-lam(h*p+f.diff(x)+C*J+f-T))==0
        a,b,e,g=row
        lead=s.expand(d**2*a+2*d*c*C*b+(c*C)**2*e+g)
        if m==4:
            assert s.expand(lead-(3*C**2*(d-4*c)**2/16+3*d*d/2-Q(1,6)))==0
        elif h==x:
            assert s.expand(lead.coeff(C,2)-3*(2*d-5*c)**2/25)==0
        else:
            assert lead==3*d*d-Q(1,3)
            r=s.expand(lam(J*W*(d*W+c*C*x)**2))
            assert s.expand(r.coeff(C,3)+6*(2*d-5*c)**2/125)==0
            print(5,"first remainder, cubic coefficient",s.factor(r.coeff(C,3)))
    if m==4:
        for n in range(3):
            assert lam(W**(n+1))==0
            assert all(not lam(p).has(T) for p in [J*W**(n+2),L*W**n])
        e1,e2,e3=lam(J*W**5).coeff(T),lam(W**4),lam(L*W**3).coeff(T)
        print(4,"linear comparison",e1,e2,e3)
        conflict=s.factor((d*d*e1-2*d*e2+e3).subs(C**2,Q(8,9)/d**2-8))
        assert s.cancel(conflict+(3*d-1)**2*(189*d*d+18*d-16)/(18*d*d))==0
        print(4,"after substituting the constant slope",conflict)
print("all polar identities passed over the rationals")
