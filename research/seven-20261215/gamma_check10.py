"""G136d. New L. Independent jets and lexicographic elimination in QQ(sqrt(2))."""
from sympy.polys.rings import ring
import sympy as s

K = s.QQ.algebraic_field(s.sqrt(2))
u = K.unit
T, x, t, p, q, n, l, m, g, h, j, o = ring('x,t,p,q,n,l,m,g,h,j,o', K)


def clean(w):
    return T.from_dict({k: v for k, v in w.items() if v})


def coeff(w, i):
    return T.from_dict({(a, 0, *e): k for (a, b, *e), k in w.items() if b == i})


def equations():
    P = 1 + 10*t + 27*t*t
    A, B = t**3*(1+t), t**2*(1+4*t)
    C3 = (72-21*p+3*q-18*u)/2
    C = 3*t/2 + C3*t**3 - 2*n*t**4
    E = 1 + p*t + q*t**2 - 4*n*t**3
    G = g*t + h*t**2
    ib = T.from_expr(s.invert(B.as_expr(), P.as_expr()))
    U = A*ib % P
    V = (C-U*E)*ib % P
    assert not clean((A-U*B) % P) and not clean((C-U*E-V*B) % P)
    D = (U*G+V*E) % P
    D += P*(l-coeff(D, 0)+(m-coeff(D, 1)-10*(l-coeff(D, 0)))*t+n*n*t*t/27)
    J = (V*G) % P
    J += P*(-coeff(J, 0)+(j-coeff(J, 1)+10*coeff(J, 0))*t)
    assert not clean((D-U*G-V*E) % P) and not clean((J-V*G) % P)
    assert [coeff(D, i) for i in (0, 1, 4)] == [l, m, n**2]
    assert [coeff(J, i) for i in (0, 1, 4)] == [T.zero, j, T.zero]
    a = A + C*x + D*x**2 + J*x**3
    b = B + E*x + G*x**2
    H = ((3*a-x*a.diff(x))*(P*b.diff(t)-P.diff(t)*b)
         - (2*b-x*b.diff(x))*(P*a.diff(t)-P.diff(t)*a))
    # Substitute x = 6 sqrt(2) t^4 Z, divide by -108 t^8.
    F = [[T.zero]*5 for _ in range(10)]
    for (a0, b0, *e), k in clean(H).items():
        i = 4*a0+b0-8
        assert i >= 0 and a0 <= 4
        if i <= 9:
            F[i][a0] += T.from_dict({(0, 0, *e): k*(6*u)**a0/(-108)})
    assert F[0] == [T.one, -2*T.one, T.one, T.zero, T.zero]
    cond = coeff(J, 3)+coeff(D, 3)*n+C3*n**2+n**3
    return F, cond


def sub(F, cond, var, rel):
    c = rel.coeff(var)
    assert c
    expr = clean(var-rel/c)
    assert expr.degree(var) <= 0 and not clean(rel.compose(var, expr))
    print("pivot", var, K.to_sympy(c))
    for row in F:
        for k, w in enumerate(row):
            row[k] = clean(w.compose(var, expr))
    return clean(cond.compose(var, expr))


def evaluate(F, degree, z, derivative):
    powers = [[T.one]+[T.zero]*degree]
    for _ in range(4):
        powers.append([sum(a*b for a, b in zip(z[:i+1], powers[-1][i::-1]))
                       for i in range(degree+1)])
    return clean(sum(w*(k if derivative else 1)*powers[k-derivative][degree-i]
                     for i in range(degree+1) for k, w in enumerate(F[i])
                     if k >= derivative))


def jet(F, degree):
    z = [T.one]
    for i in range(1, degree):
        z.append(-evaluate(F, i, z, 1)/2)
        assert not evaluate(F, i, z, 1)
    return evaluate(F, degree, z, 0)


def check():
    F, cond = equations()
    cond = sub(F, cond, l, jet(F, 1))
    cond = sub(F, cond, q, q-o+8*n/9-4*p+16)
    cond = sub(F, cond, n, jet(F, 2))
    cond = sub(F, cond, j, cond)
    assert not cond
    sub(F, cond, m, jet(F, 3))
    sub(F, cond, h, jet(F, 4))
    assert not any(jet(F, k) for k in range(1, 5))
    eqs = [jet(F, k).as_expr() for k in range(5, 10)]
    variables = [w.as_expr() for w in [g, p, o]]
    assert all(f.free_symbols <= set(variables) for f in eqs)
    print("total degrees", [s.Poly(f, *variables).total_degree() for f in eqs])
    basis = s.groebner(eqs, *variables, extension=s.sqrt(2))
    print(basis)
    assert list(basis) == [1]


if __name__ == '__main__':
    check()
