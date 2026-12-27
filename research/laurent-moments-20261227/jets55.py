"""G2835-2851. Exact rational checks via direct linear systems."""
from math import gcd
from sympy import Matrix, Poly, QQ, Rational as R, symbols

w = symbols("w")
W = Poly(w, w, domain=QQ)
one, zero = W**0, 0*W


def terms(P):
    return [(i, v) for (i,), v in P.terms() if v]


def negpower(A, H, r):
    # res A H^(-r/N) via y=1/w. All powers of y used are nonnegative.
    N = H.degree()
    h = sum(v*W**(N-i) for i, v in terms(H))-one
    out, term = one, one
    for j in range(1, max(0, A.degree()-r+1)+1):
        term = term*h*((R(-r, N)-j+1)/j)
        out += term
    return sum(v*out.nth(i-r+1) for i, v in terms(A) if i >= r-1)


def invariant(F, G, j, r, scale):
    # Extract a bivariate coefficient after substituting t=T*w^-scale.
    N, M = F[0].degree(), G[0].degree()
    d = scale*j+N+M-r

    def normalized(L, deg):
        return {(i, scale*i+deg-k): v for i, f in enumerate(L) for k, v in terms(f)}

    def prod(A, B):
        ans = {}
        for (a, b), u in A.items():
            for (e, f), v in B.items():
                if a+e <= j and b+f <= d:
                    key = a+e, b+f
                    ans[key] = ans.get(key, 0)+u*v
        return {k: v for k, v in ans.items() if v}

    base = normalized(F, N)
    assert base.pop((0, 0)) == 1
    assert all(min(i, k) >= 0 for i, k in base)
    term = prod(normalized(G, M), normalized([f.diff() for f in F], N-1))
    val, coeff = term.get((j, d), 0), 1
    for z in range(1, j+d+1):
        term = prod(term, base)
        if not term:
            break
        coeff *= (R(-r, N)-z+1)/z
        val += coeff*term.get((j, d), 0)
    return val


def jac(F, G, P, Q, j):
    return sum((P-i)*F[i]*G[j-i].diff()-(Q-j+i)*F[i].diff()*G[j-i]
               for i in range(j+1))


def run(H, K, P, Q, a, b, depth, phi, psi, rot=1, twist=0):
    N, M = H.degree(), K.degree()
    F, G = [H], [K]
    E = P+Q
    assert H.nth(0) == 0 and H.LC() == 1 and P*M == N*Q
    assert gcd(a, b) == 1 and phi**M == psi**N
    J = jac(F, G, P, Q, 0)
    assert J.degree() == 0
    k0 = R(E*N-P, a*N+b*P)
    highs = []
    for j in range(1, depth+1):
        c = j*b//a
        rr = R((E-j)*N, P)
        high = rr.q == 1 and rr > c+1
        m = N+M+c
        basis = [(W**i, zero) for i in range(N+c+1)]
        basis += [(zero, W**i) for i in range(M+c+1)]
        cols = [(P-j)*A*K.diff()+P*H*B.diff()-Q*A.diff()*K-(Q-j)*H.diff()*B
                for A, B in basis]
        err = jac(F+[zero], G+[zero], P, Q, j)
        rows = [[L.nth(i) for L in cols] for i in range(m)]
        rhs = [-err.nth(i) for i in range(m)]
        assert Matrix(rows).rank() == m-int(bool(high))

        def add(row, val):
            rows.append(row)
            rhs.append(val)

        if high:
            r = int(rr)
            highs.append(j)
            assert negpower(err, H, r) == 0
            assert all(negpower(L, H, r) == 0 for L in cols)
            row = [negpower(H.diff()*B-K.diff()*A, H, r) for A, B in basis]
            assert (j-twist*(r-1)) % rot == 0
            wanted = R((-1)**j, j+1)
            add(row, wanted-invariant(F, G, j, r, (b+a-1)//a))

        const = 0
        if j == E:
            const = -sum((Q-i)*F[E-i].nth(0)*G[i].nth(0)
                         for i in range(1, E))/(Q*K.nth(0))
        add([A.nth(0) for A, B in basis], const)
        k, rem = divmod(j, a)
        if rem == 0 and k != k0:
            add([A.nth(N+c) for A, B in basis], phi.nth(k))
        for i in range(c+int(rem != 0 or k == k0)):
            value = R((-1)**(i+j)*(i+1), j+1) if (Q-j+twist*i) % rot == 0 else 0
            add([B.nth(i) for A, B in basis], value)

        Mtx = Matrix(rows)
        sol, params = Mtx.gauss_jordan_solve(Matrix(rhs))
        assert not params.rows and Mtx*sol == Matrix(rhs)
        A = sum((u*sol[i] for i, (u, v) in enumerate(basis)), zero)
        B = sum((v*sol[i] for i, (u, v) in enumerate(basis)), zero)
        F.append(A)
        G.append(B)
        assert jac(F, G, P, Q, j).is_zero
        assert all((P-j+twist*i) % rot == 0 for i, _ in terms(A))
        assert all((Q-j+twist*i) % rot == 0 for i, _ in terms(B))
        if high:
            assert invariant(F, G, j, r, (b+a-1)//a) == wanted
        if not rem:
            assert A.nth(N+c) == phi.nth(k) and B.nth(M+c) == K.LC()*psi.nth(k)
        if j == E:
            assert sum((Q-i)*F[E-i]*G[i] for i in range(E+1)).is_zero
    print("N M P Q slope depth", N, M, P, Q, R(a,b), depth,
          "boundary index", k0, "extra levels", highs,
          "final nonzeros", len(terms(F[-1])), len(terms(G[-1])))


base = one+W+2*W**2
for m in (2, 3, 4, 5):
    # P=N=m+1, Q=M=m, slope m-1, rotation of order m.
    run(W**(m+1)+W, W**m+R(m, m+1), m+1, m, m-1, 1,
        2*m+4, base**(m+1), base**m, m, -(m+1))
run(W**4+W, W**6+R(3,2)*W**3+R(3,8), 2, 3, 1, 2,
    7, (1+W)**2, (1+W)**3)
