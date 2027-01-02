"""Exact coefficient matrices over both root fields. No inverse of a parameter polynomial."""
from sympy import QQ, Symbol, sqrt
def ttest(q,r,D,sign=1,verbose=False):
    N=2*q+1
    t=sign*sqrt(QQ.to_sympy(QQ(q+1,3)))
    K=QQ if t.is_Rational else QQ.algebraic_field(t)
    h=K.from_sympy(1/(2*t-1))
    R=K.poly_ring(Symbol("m"))
    x=R.gens[0]
    z=[R.zero]*(N+1)
    for i,a in [(0,R.one),(r,R.one),(D,x)]:
        for j,b in [(0,R.one),(r,R.one),(D,x)]:
            z[N-i-j]+=a*b
    d=[R.zero]*(N+1)
    d[N]=R(h)
    def residue(k):
        L=1-k
        return sum((L*d[j]+6*z[j])*d[k-j]+3*z[j]*z[k-j]
                   for j in range(max(1,k-N),min(k,N+1)))
    for i in range(N-1,0,-1):
        coef=2*((1-N-i)*h+3)
        assert coef
        d[i]=-residue(N+i)*R(K.one/coef)
        assert not residue(N+i)
    vals=[(residue(i),(1-2*i)*d[i]+3*z[i]) for i in range(N,1,-1)]
    g=R.zero
    for i,(a,b) in enumerate(vals):
        for c,d0 in vals[:i]:
            g=g.gcd(a*d0-b*c)
        if verbose:print(N-i,g.degree())
        if g and g.monic()==x**g.degree():break
    assert g and (g.monic()==x**g.degree()),(q,r,D,g)
    return N-i,g.degree()

for sign in (1,-1):
    print("q=8 r=3 D=4 T sign",sign,"(last row, gcd degree)",ttest(8,3,4,sign))
