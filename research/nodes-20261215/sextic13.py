"""G187: the top three coefficients of the plane Jacobian, over Q."""
from sympy import (Poly, Rational, S, diff, expand, gcd, groebner, invert,
                   linear_eq_to_matrix, rem, symbols)

x, z, a, b, c, d, H = symbols("x z a b c d H")
w = (x-1)/2
g = x*x-1
Q = x**4+a*x**3+b*x**2+c*x+d


def leading():
    # u(z)^2 (1-z^2) = (z^4 Q(1/z))^3 modulo z^10.
    target = Poly((1+a*z+b*z**2+c*z**3+d*z**4)**3, z)
    u = [S.One]
    for i in range(1, 10):
        cross = sum(u[j]*u[i-j] for j in range(1, i))
        prev = sum(u[j]*u[i-2-j] for j in range(i-1))
        u.append(expand((target.nth(i)-cross+prev)/2))
    return sum(v*x**(5-j) for j, v in enumerate(u[:6])), u[6:]


P, constraints = leading()


def check_leading():
    # If a+c=0, Q(1) is b+d+1 and must be nonzero.
    even = groebner(constraints+[a+c, z*(b+d+1)-1],
                    d, c, a, z, b, order="grevlex").fglm(order="lex")
    odd = groebner(constraints+[z*(a+c)-1],
                   d, c, b, z, a, order="grevlex").fglm(order="lex")
    ideals = [
        (even, [a, c, b**2+2*b+10, 4*d+2*b+5]),
        (odd, [a**4+1480*a**2+9680, 164*b-59*a**2+620,
               451*c-21*a**3+655*a, 164*d+215*a**2+840])]
    for basis, conditions in ideals:
        assert all(basis.reduce(eq)[1] == 0 for eq in conditions)
        print("G187 leading equations", conditions)


def jac(i, j, B, C):
    return expand(j*(g*diff(B, x)-2*x*B)*C - i*(g*diff(C, x)-2*x*C)*B)


def moments():
    # H=product of the two shared roots. r_i=c0/t_i denotes the three
    # reciprocal roots. Their elementary symmetric functions are e1,e2,e3.
    b0 = (3*H-1)/2
    kap = (H**2-1)/4
    e1, e2, e3 = w-b0, H**2, -H*kap
    p = w**2+(1-2*H)*w-H*(H+1)
    total = e1**2-2*e2+H*e1
    tr = expand(4*p-total-3*kap)
    second = expand(6*p**2-3*p*(total+3*kap)+e2**2-2*e1*e3
                    + H*(e1*e2-3*e3)+H**2*e2+2*kap*total+3*kap**2)
    # Independent via trace of squares of the four T roots.
    s2 = e1**2-2*e2
    s3 = e1*s2-e2*e1+3*e3
    s4 = e1*s3-e2*s2+e3*e1
    sumsq = p**2+3*(p-kap)**2-2*(p-kap)*total+s4+2*H*s3+H**2*s2
    assert expand(2*second-tr**2+sumsq) == 0
    assert expand(4*tr+14*H**2+12*H*x-3*x**2+1) == 0
    return tr, second


def eliminate(equations, variables, par, phi, reduce):
    """Eliminate a linear system by pivots in Q[par]/(phi) only."""
    A, B = linear_eq_to_matrix(equations, variables)
    M = A.row_join(B).tolist()
    rank = 0
    pivots = []
    for j in range(len(variables)):
        use = next((i for i in range(rank, len(M)) if M[i][j] != 0), None)
        if use is None:
            continue
        M[rank], M[use] = M[use], M[rank]
        pivot = M[rank][j]
        assert pivot.free_symbols <= {par}
        inv = invert(pivot, phi, par)
        M[rank] = [reduce(inv*v) for v in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][j] != 0:
                M[i] = [reduce(u-v*M[i][j]) for u, v in zip(M[i], M[rank])]
        rank += 1
        pivots.append(j)
    assert all(not any(row[:-1]) for row in M[rank:])
    tail = [row[-1] for row in M[rank:]]
    free = [i for i in range(len(variables)) if i not in pivots]
    sub = {variables[j]: M[i][-1]-sum(M[i][l]*variables[l] for l in free)
           for i, j in enumerate(pivots)}
    print("matrix", A.shape, "rank", rank, "free", free)
    return sub, tail


def check_case(odd):
    if odd:
        par = a
        phi = a**4+1480*a**2+9680
        sub = {d: -(215*a**2+840)/164, c: (21*a**3-655*a)/451,
               b: (59*a**2-620)/164}
    else:
        par = b
        phi = b**2+2*b+10
        sub = {d: -(2*b+5)/4, c: 0, a: 0}
    assert Poly(phi, par).is_irreducible

    def mod(f):
        return rem(expand(f), phi, par)

    V, U = mod(P.subs(sub)), mod(Q.subs(sub))
    scale = mod(jac(3, 2, V, U))
    assert scale != 0 and scale.free_symbols <= {par}
    k = symbols("k0:9")
    R = sum(k[i]*x**i for i in range(5))
    L = sum(k[5+i]*x**i for i in range(4))

    def solve3(trace):
        pol = mod(jac(3, 1, V, L)+jac(2, 2, R, U)+scale*trace)
        assert Poly(pol, x).degree() == 8
        return eliminate(Poly(pol, x).all_coeffs(), k, par, phi, mod)

    tr, second = moments()
    eq, (last,) = solve3(tr)
    assert set(k)-eq.keys() == {k[4]}
    cond = mod(last*invert(Poly(last, H).LC(), phi, par))
    assert cond == (H**2+3*H*a/14+15*a**2/8036+Rational(643, 2009)
                    if odd else H**2-6*b/49-Rational(1, 7))
    print("necessary at T^3", cond)

    def red(f):
        return mod(rem(expand(f), cond, H))

    assert not red(last)
    B2, C1 = expand(R.subs(eq)), expand(L.subs(eq))
    h = symbols("h0:7")
    B1 = sum(h[i]*x**i for i in range(4))
    C0 = sum(h[4+i]*x**i for i in range(3))
    pol = red(jac(3, 0, V, C0)+jac(2, 1, B2, C1)+jac(1, 2, B1, U)-scale*second)
    assert Poly(pol, x).degree() == 7
    eq2, tail = eliminate(Poly(pol, x).all_coeffs(), h, par, phi, red)
    assert len(eq2) == 6 and len(tail) == 2
    assert all(u.free_symbols <= {H, par} for u in tail)
    # Eliminate H between the two final degree-at-most-one conditions.
    (u, v), (s, t) = [(expand(f).coeff(H), f.subs(H, 0)) for f in tail]
    assert tail == [expand(u*H+v), expand(s*H+t)]
    if odd:
        obstruction = mod(u*t-s*v)
    else:
        assert s == 0
        obstruction = t
    assert gcd(Poly(obstruction, par), Poly(phi, par)).degree() == 0
    assert groebner(tail+[cond, phi], H, par).polys[0].as_expr() == 1
    print("T^2 obstruction", obstruction, "coprime to", phi)

    # Cross-check the other normal form provided by the (3,3) calculation.
    _, (other,) = solve3(3*(w-2)*(w+1))
    assert other.free_symbols <= {par}
    assert gcd(Poly(other, par), Poly(phi, par)).degree() == 0
    print("(3,3) T^3 obstruction", other)


if __name__ == "__main__":
    check_leading()
    check_case(False)
    check_case(True)
