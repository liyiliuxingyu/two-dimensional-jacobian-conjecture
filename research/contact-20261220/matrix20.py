"""Independent rank argument for G316, using normalized polynomial columns."""
from itertools import combinations
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

v,b,z,t=s.symbols("v b z t")
G=[s.Integer(1),s.Integer(1),v,b]
F=[s.Integer(1)]
for i in range(1,7):
    # Solve G F' = z G' F, without a binomial expansion.
    F.append(s.cancel(sum(G[h]*F[i-h]*(z*h-(i-h))
                          for h in range(1,min(i,3)+1))/i))
a=s.cancel(F[5]*120/(z*(z-1)))
c=s.cancel(F[6]*720/(z*(z-1)))
D=s.cancel(s.resultant(a,c,b)/(-360*(z-2)))
U=a.coeff(b,0)
V=a.coeff(b,1)
assert s.degree(D,v)==5 and not s.expand(s.resultant(U,V,v)-14400*(z-2)*(2*z-3)*(3*z-4))


def cols(m,n,N):
    M=s.zeros(N,m+n)
    for i in range(m):
        for j in range(4):
            if 1<=i+j<=N:
                M[i+j-1,i]+=G[j]*(i-(t-1)*j)
    for j in range(n):
        for i in range(5):
            if 1<=i+j<=N:
                M[i+j-1,m+j]+=F[i]*((t-z)*i-z*j)
    return M


def numerator(M):
    A=M.det(method="domain-ge")
    return s.fraction(s.cancel(A.subs(b,-U/V)))[0]


def roots(R):
    assert R!=0
    return {a for a in s.polys.polytools.ground_roots(R,z) if 5<=4*a and 3*a<4}


def early():
    M=cols(3,2,5)
    J=numerator(M)
    R=s.resultant(J,D,v)
    K=((t-1)**5*z**10*(3*z-2)*(z-3)**2*(2*z-1)**3*(z-t)**5*
       (z-2)**8*(z-1)**10*(2*z-3)**10*(3*z-4)**11)
    E=s.Poly(s.cancel(R/K),z,t,domain=s.QQ)
    E=E.mul_ground(-40/E.coeff_monomial(t**15))
    assert E.total_degree()==15
    print("G316 direct determinant, total resultant degree",s.Poly(R,z,t).total_degree())
    h,l=s.symbols("h l")
    r=h+l+1
    p=4*r+1
    q=3*r+1
    for j in (h+1,r+h+1):
        g=s.Poly(0,h,l)
        for (i,k),x in E.terms():
            g+=x*s.Poly(p,h,l)**i*s.Poly(p+q-j,h,l)**k*s.Poly(q,h,l)**(15-i-k)
        assert g.TC()<0 and all(x<0 for x in g.coeffs())
        print("G316",j,len(g.terms()),"strictly negative coefficients",g.TC())
    M[4,4]-=(4-3*z)*F[4]
    R=s.resultant(D,numerator(M.subs(t,2*z-1)),v)
    assert not roots(R)
    print("G316 forced matrix at 2r+1, resultant degree",s.degree(R,z))


def late():
    W=s.Matrix([[G[i],(i+1)*G[i+1] if i<3 else 0,i*G[i],(i+1)*F[i+1]]
                for i in range(4)])
    g=numerator(W)
    R=s.resultant(g,D,v)
    z0=s.Rational(9,7)
    v0=s.Rational(2,7)
    assert roots(R)=={z0}
    d=s.Poly(s.gcd(D.subs(z,z0),g.subs(z,z0)),v,domain=s.QQ).monic()
    assert d.as_expr()==v-v0
    b0=s.cancel((-U/V).subs({z:z0,v:v0}))
    assert b0==s.Rational(1,49)
    M=cols(2,1,4)
    m=M.subs({z:z0,v:v0,b:b0,t:s.Rational(10,7)})
    assert m[:3,:].det()==-s.Rational(54,117649)
    print("G316 Wronskian columns, resultant degree",s.degree(R,z),
          "exception",z0,v0,b0,"minor",m[:3,:].det())
    q=M[:3,:2].subs(t,z)
    minors=[numerator(q.extract(row,[0,1])) for row in combinations(range(3),2)]
    d=s.gcd_list([s.resultant(D,a,v) for a in minors])
    assert not roots(d)
    print("G316 at q, common factor of minor resultants",s.factor(d))


if __name__=="__main__":
    early()
    late()
