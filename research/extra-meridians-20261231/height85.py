"""Exact finite checks for G5444--G5453. Python -B, SymPy."""
import sympy as s

x, a, u = s.symbols('x a u')
for d in range(1, 21):
    m = 2*d+1
    P = s.legendre(d, a/2)
    B = s.Poly(P+sum(2*s.legendre(j, a/2)*s.chebyshevt(d-j, x/2)
                      for j in range(d)), x, a, domain=s.QQ)
    assert s.expand(B.as_expr().subs(x,a)-m*P) == 0
    h = s.Poly(2*s.chebyshevt(m,x/2), x, a, domain=s.QQ) - s.Poly(
        x-a, x, a, domain=s.QQ)*B**2
    assert (h.diff(a)-s.Poly(m*P, x, a, domain=s.QQ)*B).is_zero
    assert h.degree(x)==d
    def coeff(i):
        return s.Poly(h.as_expr().coeff(x,i),a,domain=s.QQ)
    # Extract S as a formal square root in successive even offsets.
    # S^(-2) has order -2m and does not affect the indicated coefficients.
    t = s.Poly(s.expand(2*s.chebyshevt(m, (u+a)/2)),u)
    C = [s.Poly(1,a,domain=s.QQ)]
    for j in range(1,d+4):
        w = s.Poly(t.nth(m-j) if j <= m else 0,a,domain=s.QQ)
        for i in range(1,j):
            w -= C[i]*C[j-i]
        C.append(w.mul_ground(s.Rational(1,2)))
    assert C[d] == s.Poly(m*P,a,domain=s.QQ)
    b = C[d+1]
    assert coeff(d)==2*b
    assert 2*b.diff()==C[d]
    assert b==s.Poly(m*(a*a-4)*s.diff(P,a)/(2*d*(d+1)),a,domain=s.QQ)
    assert b.gcd(b.diff()).degree()==0
    G = s.Poly(s.diff(P,a),a,domain=s.QQ)
    for e in (-2,2):
        assert s.expand(h.as_expr().subs(a,e))==e
    if d >= 2:
        D = s.Poly(m*(4-a*a)*P/(m*m-9),a,domain=s.QQ)
        assert D.gcd(G).degree()==0
        assert (C[d+2]-D).rem(G).is_zero
        assert (coeff(d-1)-2*D).rem(G).is_zero
    if d >= 3:
        z = s.Poly(24*a/(m*m-25),a,domain=s.QQ)
        assert (C[d+3]-z*D).rem(G).is_zero
        assert (coeff(d-2)-(2*z+s.Poly(3*a,a,domain=s.QQ))*D).rem(G).is_zero
        T = s.Poly(s.resultant(G.as_expr(),x-D.as_expr(),a),x)
        assert T.sqf_part().degree()==(d//2 if d%2==0 else d-1)
    print('d=%d m=%d inner=%d Laurent, differential and contact checks OK' %
          (d,m,G.degree()))
    if d==16:
        e=s.Rational(99,50)
        assert G.eval(e)!=0
        # q^4=4 q^2-2, r=q^2-2, q^3=rq+2q
        V=s.Poly(B.as_expr().subs(a,e), x, domain=s.QQ)
        W=V.rem(s.Poly(x**4-4*x*x+2,x,domain=s.QQ))
        nums=[W.nth(0)+2*W.nth(2),W.nth(1)+2*W.nth(3),W.nth(2),W.nth(3)]
        assert all(1000*c<bnd for c,bnd in zip(nums,[696,-153,-156,-78]))
        r=s.Rational(1414,1000)
        q=s.Rational(1847,1000)
        assert r*r<2 and q*q<2+r and 696-153*q-156*r-78*r*q<0
        assert V.count_roots(-2,2)==d
        print('fixed-grid counterexample, coefficients 1,q,r,rq:', nums)
print('Finite polynomial checks only. No Keller map constructed.')
