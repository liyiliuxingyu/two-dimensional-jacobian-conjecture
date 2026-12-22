"""G209. Independent construction and straight-line ideal certificate over QQ."""
from sympy import QQ_I, QQ
from sympy.polys.rings import ring

if not __debug__:
    raise RuntimeError("Run without -O")


def conic():
    # Normalize P,Q,alpha,g,j by u^2,u,u,u,u^2 (after the i rotation).
    R, x, z, u, F, E, L, g, j = ring("x,z,u,F,E,L,g,j", QQ_I)
    I = QQ_I(0, 1)
    G = 1 + 3*x**2 + 3*x**4
    P0 = x**3*G**2
    Q0 = x**2*G*(1+x**2)
    P1 = x*G*(3*R.one/2 + 3*(F-1)*x**2/2
              + (6*g-12*E-6)*I*x**3/4 + 15*u*x**4)
    Q1 = 1 + I*E*x + F*x**2 + I*g*x**3 + (10*u+F-1+L)*x**4 + 12*u*x**6
    inv = -(9*x**3+3*x)/2
    assert not (inv*Q0.diff(x)-1) % G
    a = (-inv*Q1) % G
    tangent = a*P1.diff(x)+a**2*P0.diff(x).diff(x)/2

    def lift(f):
        # Coefficients in u,F,E,L,g,j are allowed.
        return sum(f.coeff_wrt(x,k)*x**(k%2)*(z+x*x)**(k//2)
                   for k in range(f.degree(x)+1))

    def layer(f, k):
        return f.coeff_wrt(z, k)

    p, q = lift(u*u*P0), lift(u*Q0)
    p += z*lift(u*P1-layer(p,1))
    q += z*lift(Q1-layer(q,1))
    p += z*z*lift(((-tangent-layer(p,2)) % G) + I*j*G)
    assert layer(p,0)==u**2*P0 and layer(q,0)==u*Q0
    assert layer(p,1)==u*P1 and layer(q,1)==Q1
    assert not (layer(p,2)+tangent) % G
    M = (3*p-z*p.diff(z))*q.diff(x)-(2*q-z*q.diff(z))*p.diff(x)
    A = layer(M,0).exquo(u**3*x**10)
    B = layer(M,1).exquo(u**2*x**5)
    C = layer(M,2).exquo(u)
    D = layer(M,3)
    assert A==6*G**2 and C.coeff_wrt(x,0)==-3*R.one/2
    disc = B**2-4*A*C
    j0 = (13*L/4-2*L*E+L*g+R.one/2-E/4-F/2+g/2
          +5*u/2-E*F/2+4*E*u-g*u/2)
    g0 = E-9*L**2/16
    assert not disc.coeff_wrt(x,0)
    assert disc.coeff_wrt(x,1)==(j-j0)*(-48*I)
    assert disc.coeff_wrt(x,2).compose(j,j0)==144*(g-g0)
    # Coefficients modulo x^10 in the reduced discriminant.
    obstruction = (C*disc+2*x**5*A*B*D) % (x**10)
    obstruction = obstruction.compose(j,j0).compose(g,g0)
    assert all(not obstruction.coeff_wrt(x,k) for k in range(3))
    S = ring("F,u,E,L", QQ, order="grevlex")[0]
    out = []
    for k in range(3,10):
        f = obstruction.coeff_wrt(x,k)*((-I)**k)
        p = S.zero
        for (a,b,c,d,e,h,m,n),v in f.items():
            assert a==b==m==n==0 and not v.y
            p[d,c,e,h] = v.x
        out.append(p.monic())
    assert [sum(f.LM) for f in out]==[3,4,5,6,7,8,7]
    assert [len(f) for f in out]==[11,19,25,57,75,78,74]
    return out


CHAIN = (
    (1,-1), (2,-1), (3,-1), (4,-1), (5,-1), (6,-1),
    (7,0), (8,0), (9,7), (8,7), (9,8), (9,0),
    (16,15), (14,12), (15,12), (14,13), (13,11), (10,9),
    (10,8), (25,17), (25,19), (25,14), (25,13), (24,0),
    (18,0), (24,22), (20,18), (18,15), (17,14), (23,21),
    (22,20), (23,20), (22,19), (21,16), (20,15), (21,15),
    (19,14), (31,26), (30,18), (31,21), (30,20), (31,16),
    (30,15), (31,15), (30,14), (29,10), (28,23), (29,23),
    (23,8), (22,18), (23,18),
)


def unit_certificate():
    ps = conic()
    R = ps[0].ring
    bounds = [sum(p.LM) for p in ps]
    active = [0]
    for i,j in CHAIN:
        if j < 0:
            terms = {i: R.one}
        else:
            m = R.monomial_lcm(ps[i].LM, ps[j].LM)
            def scale(k):
                return R.one.mul_monom(R.monomial_div(m,ps[k].LM))
            terms = {i: scale(i), j: -scale(j)}
        v = sum(q*ps[k] for k,q in terms.items())
        order = sorted(active, key=lambda k: (bounds[k]-sum(ps[k].LM),R.order(ps[k].LM)))
        qs,h = v.div([ps[k] for k in order])
        assert h and len(qs)==len(order)
        for k,q in zip(order,qs):
            terms[k] = terms.get(k,R.zero)-q
        # Check actual polynomial equality. No basis / remainder theorem needed.
        assert h==sum(q*ps[k] for k,q in terms.items())
        assert h.monic()*h.LC==h
        bounds.append(max(bounds[k]+sum(q.LM) for k,q in terms.items() if q))
        active.append(len(ps))
        ps.append(h.monic())
    assert ps[-1]==R.one and max(bounds)<=11
    print("G206: inputs",len(ps)-len(CHAIN),"steps",len(CHAIN),
          "degree bound",max(bounds),"last",ps[-1])


def weights():
    from sympy import expand, symbols, linsolve
    # n=2. Remove the two leading faces and the two translations, X-cY.
    for d in [3,2]:
        allowed = set()
        for j in range(d+2):
            for i in range(2*d+3-2*j):
                if i+j<2 or i+2*j<4 or i+3*j<d+3:
                    continue
                if i==0 or i+2*j==2*d+2 or (i,j)==(d,1):
                    continue
                if d==3 and (i,j)==(1,3):
                    continue
                allowed.add((i,j))
        assert allowed==({(1,2),(2,2),(3,2),(4,1),(5,1),(6,0),(7,0)}
                         if d==3 else {(1,2),(3,1),(5,0)})
        print("G204 n=2",d,sorted(allowed))
    # n=1,b=4. Leading term at u=0 fixed. Translation kills [t^2 v].
    u,w,k,d = symbols("u w k d")
    for power,lead,target in [(3,(0,0,2,-3,1),6),(2,(0,0,-2,1),5)]:
        # A_j = u^(power+3-j) P_j(1/u). Only A_0,A_1 and the
        # first two terms of A_2 can enter the displayed restrictions.
        m = power+3
        p0 = symbols("p1:"+str(m))
        p1 = list(symbols("q1:"+str(m-1)))
        p1[m-4] = 0
        A0 = sum(c*u**(i+1) for i,c in enumerate(p0))
        A1 = sum(c*u**(i+1) for i,c in enumerate(p1))
        A2 = lead[2]+d*u
        poly = expand((1+u)**2*A0+(1+u)*(w+k*u**2)*A1+(w+k*u**2)**2*A2)
        eq = [poly.coeff(w,j).coeff(u,i) for j in (0,1) for i in range(target-3*j)]
        xs = list(p0)+[v for v in p1 if v!=0]
        rows = list(linsolve(eq,xs))
        assert len(rows)==1
        ans = dict(zip(xs,rows[0]))
        if power==3:
            assert expand(A0.subs(ans)-2*k**2*u**4+d*k**2*u**5)==0
            assert expand(A1.subs(ans)+4*k*u**2-p1[-1]*u**4)==0
        else:
            assert expand(A0.subs(ans)-2*k**2*u**4)==0
            assert expand(A1.subs(ans)-p1[-1]*u**3)==0
        print("G204 n=1",power,A0.subs(ans),A1.subs(ans))


def rank_certificate(p=43, i=36):
    # Direct polynomial coefficients in several variables, without interpolation.
    from sympy import GF, Matrix, Poly, symbols
    from itertools import combinations
    ix = symbols("ix")
    f = Poly.from_list([59049,610173,2762910,7024752,10524600,8730000,3100000],
                       ix,modulus=13)
    assert f.degree()==6 and f.is_irreducible
    K = GF(p)
    R,z,t,u,h,*ys = ring("z,t,u,h,y0,y1,y2,y3,y4,y5", K)
    i = K(i)
    assert not (59049*i**6+610173*i**5+2762910*i**4+7024752*i**3
                +10524600*i**2+8730000*i+3100000)
    j = (19683*i**5+167670*i**4+616680*i**3+1222839*i**2
         +1287120*i+566000)/K(2988)
    k,l,m = ys[:3]
    b = z**3+i*z**2+j*z+k
    d = z**2+l*z+m
    a = (3*z*(z-1)*b.diff(z)-b)/9
    e = (z-1)*(a*d.diff(z)+2*d*a.diff(z))-d*a-9*b**2
    for n,v in zip((5,4,3),(l,m,k)):
        row = e.coeff_wrt(z,n)
        lead = row.coeff(v)
        assert lead and row.coeff_wrt(v,1)==R.one*lead
        root = (-row.coeff_wrt(v,0))/lead
        e,a,b,d = [f.compose(v,root) for f in (e,a,b,d)]
        assert not e.coeff_wrt(z,n)
    assert not e
    def rev(f):
        return sum(z**(f.degree(z)-m[0])*c for m,c in f.items())
    A,B,D = map(rev,(a,b,d))
    assert (A.degree(z),B.degree(z),D.degree(z))==(4,3,2)
    delta = B**3-D*A**2
    assert delta and delta==z**9*(1-z)*delta.coeff(z**9)
    a4, b3 = A.coeff(z**4), B.coeff(z**3)
    print("G207",p,"root",int(i),A,B,D)

    def inverse_mod(a,b):
        s,t = R.one,R.zero
        x,y = a,b
        while y:
            q,e = x.div(y)
            x,y,s,t = y,e,t,s-q*t
        assert x and x==R.one*x.const()
        inv = (s/x.const()) % b
        assert (a*inv) % b==1
        return inv

    def W(P,Q):
        # P=DX, Q=DY. The possible eta*D^2/t has no positive t-terms in W.
        return P.diff(t)*(D*Q.diff(z)-D.diff(z)*Q)-Q.diff(t)*(D*P.diff(z)-D.diff(z)*P)

    def vec(f,n):
        return [f.coeff_wrt(z,r) for r in range(n)]

    def minor(rows):
        n = len(rows[0])
        for ids in combinations(range(len(rows)),n):
            det = int(Matrix([[int(c) for c in rows[j]] for j in ids]).det()) % p
            if det:
                return ids,det
        raise ArithmeticError("column rank deficient")

    def check(b,half):
        H = R.one if half else h
        M = a4*b3*z**7 if half else z**5+u*z**6+a4*b3*h*z**7
        C = ((-M*inverse_mod(3*A,B)) % B)+H*B
        E = (M+3*A*C).exquo(2*B)
        assert C.coeff_wrt(z,3)==H*b3 and E.coeff_wrt(z,4)==2*a4*H
        v = ys[4] if b==3 else R.zero
        J = (B.coeff(z**3)/D.coeff(z**2))*z*D*v if b==3 else z*ys[4]+z**2*ys[5]
        F = sum(ys[i]*z**i for i in range(4))+a4*(H**2+2*v)*z**4
        P = t**3*A+t**2*E+t*F
        Q = t**2*B+t*C+J
        jac = W(P,Q)
        w4,w3,w2 = [jac.coeff_wrt(t,k) for k in (4,3,2)]
        mu = w4.coeff(z**8)
        assert mu and w4==z**8*mu
        rem = (B**2*F-A*B*J-(E*B-A*C)*C)%D
        if half:
            rho = -w3.coeff(z**6)/(4*mu)
            assert rho and not w3 % (z**6)
            eq = vec(rem,2)+vec(w2-6*mu*rho**2*z**4,5)
        else:
            t0 = (-w3).exquo(2*mu*z**4)
            assert t0.const()
            r = w2-mu*t0**2
            eq = vec(rem,2)+vec(r,4)
        n = b+2
        matrix = [[a.coeff(y) for y in ys[:n]] for a in eq]
        rhs = [sum(c*y for c,y in zip(row,ys))-a for row,a in zip(matrix,eq)]
        assert all(all(all(k==0 for k in ex[4:]) for ex in poly) for poly in rhs)
        if half:
            assert all(f==R.one*f.const() for f in rhs)
            rows = [row+[f.const()] for row,f in zip(matrix,rhs)]
            print("half",b,"augmented",minor(rows))
            return
        # Take the first n equations. For rank 3 keep the last equation separate.
        M = Matrix([[int(c) for c in row] for row in matrix[:n]])
        det = int(M.det()) % p
        assert det
        inv = M.inv_mod(p)
        values = [sum(rhs[k]*int(inv[j,k]) for k in range(n)) for j in range(n)]
        def sol(a):
            return a.compose(list(zip(ys,values)))
        assert all(not sol(f) for f in eq[:n])
        g3 = (A.coeff(z**3)*(h**3-2*h*v)
              -E.coeff_wrt(z,3)*(h**2-v)+F.coeff_wrt(z,3)*h)
        G = z**3*g3+z**4*2*a4*h*v
        G += z*((((E*B-A*C)*J-B**2*G)*inverse_mod(z*B**2,D))%D)
        assert not ((B**2*G-(E*B-A*C)*J)%D)
        w1 = W(P+G,Q).coeff_wrt(t,1)
        polys = [sol(f) for f in eq[n:]+vec(t0*r+z**4*w1,8)[4:]]
        deg = [2]*(6-n)+[3]*4
        L = b+1
        def mons(d):
            return [u**j*h**(k-j) for k in range(d+1) for j in range(k+1)]
        rows = []
        for f,d in zip(polys,deg):
            assert all(sum(k)==k[2]+k[3]<=d for k in f)
            for m in mons(L-d):
                rows.append([(m*f).coeff(c) for c in mons(L)])
        ids,val = minor(rows)
        print("quarter",b,"initial",det,"shape",len(rows),len(rows[0]),"omit",
              sorted(set(range(len(rows)))-set(ids)),"det",val)
    for b in (3,4):
        check(b,True)
        check(b,False)


if __name__=="__main__":
    weights()
    unit_certificate()
    rank_certificate()
