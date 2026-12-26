"""G205. Independent checks of the pure odd initial value problem."""
from functools import lru_cache
from math import isqrt

import sympy as sy
from flint import nmod_mpoly_ctx, nmod_mat

if not __debug__:
    raise RuntimeError("Assertions required")


@lru_cache(None)
def units(weights, n):
    if n < 0:
        return []
    if not weights:
        return [()] if n == 0 else []
    return [(a,) + b for a in range(n//weights[0]+1)
            for b in units(weights[1:], n-weights[0]*a)]


def matrix(n, weights, p, lam, target):
    assert sy.isprime(p) and (16*(4*n-3)*lam**2+24*lam-3) % p == 0
    assert (32*(4*n-3)*lam+24) % p != 0 and isqrt(3*n)**2 != 3*n
    assert n % 2 and 1 in weights
    ctx = nmod_mpoly_ctx.get(("h",) + tuple(f"x{w}" for w in weights), p)
    eta, *X = ctx.gens()
    zero = 0*eta
    D = [zero for i in range(2*n+1)]
    E = {0: eta, n: 1+zero}
    for w, x in zip(weights, X):
        assert n-2*w >= 3
        E[n-2*w] = x
    D[0], D[2*n] = -eta**2 * pow(4, -1, p), lam+zero

    def prod(A, B):
        out = {}
        for i, a in A.items():
            for j, b in B.items():
                out[i+j] = out.get(i+j, zero) + a*b
        return out

    E2 = prod(E, E)
    E3 = prod(E, E2)
    E4 = prod(E2, E2)

    def residual(t):
        out = 6*eta*E3.get(t, zero) - 3*E4.get(t, zero)
        out -= 12*D[1]*E2.get(t-1, zero) + 8*eta*D[2]*E.get(t-2, zero)
        if t == 3:
            out -= 16*D[1]*D[2]
        for i in range(max(t-2*n, 0), min(2*n, t)+1):
            a = (2*i-3)*16*D[i] + 24*(E2.get(i, zero)-eta*E.get(i, zero))
            if i == 1:
                a += 16*D[1]
            out += a*D[t-i]
        return out

    assert not residual(4*n)
    for i in range(2*n-1, 0, -1):
        f = residual(2*n+i)
        D[i] = zero+1
        a = residual(2*n+i)-f
        assert a.is_constant() and a
        D[i] = -f*pow(int(a.leading_coefficient()), -1, p)
        assert not residual(2*n+i)
        assert all(m[0] == i % 2 for m in D[i].monoms())
    assert all(not residual(t) for t in range(4))
    # Lex order with eta first. Reduce by an actual univariate leading term.
    rel = residual(2*n)
    assert rel.monoms()[0] == (2,)+(0,)*len(weights)
    rows = []
    for t in range(4, 2*n):
        f = residual(t) % rel
        if t % 2:
            f, r = divmod(f, eta)
            assert not r
        deg = (4*n-t-n*(t % 2))//2
        if deg > target or not f:
            continue
        coeff = {m[1:]: int(c) for m, c in f.to_dict().items() if not m[0]}
        assert len(coeff) == len(f)
        assert all(sum(a*b for a,b in zip(m, weights))==deg for m in coeff)
        rows += [(m, coeff) for m in units(weights, target-deg)]
    cols = {m:i for i,m in enumerate(units(weights,target))}
    A = nmod_mat(len(rows), len(cols), p)
    for i, (m, f) in enumerate(rows):
        for u, c in f.items():
            A[i, cols[tuple(a+b for a,b in zip(m,u))]] = c
    rank = A.rank()
    print(n, weights, p, lam, target, len(rows), len(cols), rank, flush=True)
    assert rank == len(cols)


def root_check():
    # Laurent coefficients in the characteristic-two partial fraction argument.
    a,b,x,t,c,d,h,S,T=sy.symbols("a b x t c d h S T")
    Y = c*a/x + d*b/(a**2+b**2)
    V = h+c*(a*a+x)/x+d*a*a/(a**2+b**2)
    expr = sy.expand(x**2*((a*a+x)*Y.diff(x) + V*Y))

    def mod2(f):
        num,_=sy.fraction(sy.cancel(f))
        assert sy.Poly(num,a,b,c,d,h,S,T,x,modulus=2).is_zero

    mod2(expr.coeff(x,0)-a**3*(c+c**2))
    mod2(expr.coeff(x,1)-a*c*(1+c+h+d*a/(a+b)))
    for g in range(3,102,2):
        # Frequencies are 1,...,g-1 and do not stay in one parity class.
        for j in range(1,g):
            seen=set()
            while j not in seen:
                seen.add(j)
                j=2*j%g
            assert {k%2 for k in seen}=={0,1}
    print("G196e-g pole coefficients modulo 2 and odd periods through 101 checked")


def expansions():
    n,p,q,T,d,R,w,B,Z,A,I,C,H,U,V=sy.symbols("n p q T d R w B Z A I C H U V")
    X=1+A+B
    small=(A,I,C,H,U,V,Z)
    off=dict.fromkeys(small,0)
    full=p*B+q*B**2+d*w*(1+T*B)+R*w*w

    def parity(poly):
        other=poly.xreplace({i:-i for i in (w,B,Z,H,V)})
        return sy.expand((poly+other)/2),sy.expand((poly-other)/2)

    def residual(S,n):
        SX=w*S.diff(w)+I*S.diff(A)+(n*B+Z)*S.diff(B)+U+V
        DX=I+n*B+Z
        return sy.expand((2*S-X**2)*(SX-X*DX) - 3*S**2
            + S*(d*w+6*X**2-3*X)-2*d*w*X**2-R*d*w**3-3*X**4+3*X**3-R*w**2*X)

    # G196h again at n=3 for the alternate approximation.
    X=1+B
    old=residual(d*w*X+R*w**2*(1-B+B**2)+C+H,3).subs(I,0)
    f0,M0=parity(old)[0],parity(X*old)[1]
    Q=1+B**2
    f1=B*(B**2+3)*Z+3*(C+B*H)-Q*U-2*B*V
    M1=(1+6*B**2+B**4)*Z+3*Q*H-(1+3*B**2)*V+6*B*C-B*(B**2+3)*U
    assert sy.expand(M0.subs(off) -
        (-4*d*w*B**2*(B**2+3)-8*R*w**2*B**3*Q+5*d**2*w**2*B*Q
         +18*d*R*w**3*B**4+R**2*w**4*B*(13*B**4+B**2-7)))==0
    linear=dict(off)
    linear.update({d:0,R:0})
    assert all(sy.expand((f0-f1).diff(v).subs(linear))==0 for v in small)
    M2=M0-M0.subs(off)-M1+3*B*(C*C+H*H)-d*w*(C+B*H)
    for powers,coeff in sy.Poly(M2,Z,C,H,U,V,d,R,B,w).terms():
        assert sum(powers[:7])>=2
        if powers[0]==0:
            assert sum(powers[1:5]) and coeff%2==0
    print("G196h linear terms and the quadratic remainder checked")

    X=1+A+B
    F=residual(full+X*A+C+H,n)
    g=F.subs(off)
    f,M=parity(F)[0],parity(X*F)[1]
    N=3*(q-1)**2/(2*q-1)**2
    P=3*q/(1+q)
    approx={n:N,p:P,T:(2*N-3)*(1-P)/(2-N)}
    g=sy.Poly(g,w,B)
    allowed={(0,1),(0,2),(1,2),(1,3),(2,1),(2,2),(3,1),(4,0)}
    for ij,a in g.terms():
        if ij not in allowed:
            assert sy.cancel(a.subs(approx))==0
    assert sy.expand(g.coeff_monomial(B)-(n-3)*(1-p))==0
    assert sy.expand(g.coeff_monomial(w**4)-R**2)==0
    c21=2*R*((n-1)*p-n+2)+(2*n-1)*T*d*d
    assert sy.expand(g.coeff_monomial(w**2*B)-c21)==0

    def divisible(poly,m):
        z=sy.Poly(sy.expand(poly.subs({n:3+8*n,p:2*p,q:2*q})),
                  n,p,q,T,B,w)
        assert all(int(c)%m==0 for c in z.coeffs())

    # Derivatives in F_even and M_odd near A=C=H=Z=0.
    for v,c,e in [(A,0, B*Q*(p-2)), (I,0,0),
                  (C,3,6*B), (H,3*B,3*Q), (U,0,-B*(B**2+3)),
                  (V,0,-(1+3*B**2)), (Z,0,Q**2)]:
        if v in (A,I,C,H,V):
            divisible(f.diff(v).subs(linear)-c,2)
        divisible(M.diff(v).subs(linear)-e,2 if v in (U,Z) else 4)
    assert sy.expand(F.diff(I).subs(off))==0
    print("G205 critical approximation, high cancellations and first variations checked")


if __name__=="__main__":
    root_check()
    expansions()
    for prime,root in [(157,74),(163,7)]:
        matrix(31,(6,4,3,2,1),prime,root,37)
