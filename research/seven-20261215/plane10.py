"""G134a-c. Exact elimination in the degree 1 + 6 case, characteristic zero."""
import sympy as s
from sympy.polys.rings import ring
from sympy import QQ_I as K


def pade():
    x, A, B, U, W = s.symbols('x A B U W')
    L = 1 + (A+B-1)*x - A*x**2
    M = 1 + (U+W-1)*x - U*x**2
    H = s.Poly(L**3 - (1-x)*M**2, x)
    basis = s.groebner([H.nth(j) for j in range(1, 5)], U, W, A, B, domain=s.QQ)
    # Nonzero B forces the nonreal conjugate pair. Check membership explicitly.
    for p in [B**2*(16*B**2+24*B+45), B**2*(2*A-2*B-3),
              B**2*(8*U-12*B-45), B**2*(8*W-12*B+27)]:
        assert basis.reduce(p)[1] == 0
    print("Pade: checked four polynomial consequences over QQ")


def clean(p):
    # Discard explicit zero entries a composition can leave in a sparse ring.
    return p.ring.from_dict({m: k for m, k in p.items() if k})


def substitute(F, variable, equation):
    equation = clean(equation)
    coeff = equation.coeff(variable)
    assert coeff
    value = clean(variable - equation / coeff)
    assert value.degree(variable) <= 0
    assert not clean(equation.compose(variable, value))
    for row in F.values():
        for j, term in enumerate(row):
            row[j] = clean(term.compose(variable, value))
    print("pivot", variable, K.to_sympy(coeff))


def coefficient(F, n, z, derivative=False):
    """Coefficient of x^n in F(x,z(x)) or F_Z(x,z(x))."""
    powers = [[z[0]] + [0]*n]
    for _ in range(6):
        powers.append([sum(a*b for a, b in zip(z[:i+1], powers[-1][i::-1]))
                       for i in range(n+1)])
    return clean(sum(w*(j if derivative else 1)*powers[j-int(derivative)][n-i]
                     for i in range(n+1) for j, w in enumerate(F[i])
                     if j >= int(derivative)))


def jets(F, n):
    """z(0)=1, determined recursively by F_Z=0, modulo x^n."""
    z = [F[0][0]]
    for i in range(1, n):
        z.append(-coefficient(F, i, z, True) / 2)
        assert not coefficient(F, i, z, True)
    return coefficient(F, n, z)


def eliminate():
    T, R, Q, a, b, c, d, e, v, r = ring('R,Q,a,b,c,d,e,v,r', K)
    I = K(0, 1)
    A, B = 3*I/2+K(3)/4, 3*I/2-K(3)/4
    U, W = 9*I/4+K(9)/2, 9*I/4-K(9)/2
    h = 135*I/16
    g = -1/h
    L = Q*(Q-1)
    # N = R L X and M = L Y
    M = (R**2+Q*g+b*R)*L+R*(A*R+c)*(Q-1)+R*(B*R+d)*Q
    N = ((R**4+2*R**2*Q*g+L*g**2+a*R**3+e*R**2)*L
         + R**2*(A*R+c)*(U/A*R+v)*(Q-1)+R**2*(B*R+d)*(W/B*R+r)*Q)
    J = ((R*N.diff(R)-N)*(M.diff(Q)*L-M*L.diff(Q))
         - R*(N.diff(Q)*L-N*L.diff(Q))*M.diff(R))
    # F = J/(h R^6) with Q = 1/x, 1/R = h x^3 Z, through x^7.
    F = {i: [T.zero]*7 for i in range(-1, 8)}
    for (m, n, *t), k in J.items():
        i = 3*(6-m)-n
        assert 0 <= m <= 6 and i >= -1
        if i <= 7:
            F[i][6-m] += T.from_dict({(0, 0, *t): k*h**(5-m)})
    substitute(F, a, F[-1][1])
    assert not any(F[-1])
    substitute(F, v, F[0][1]+2)
    assert F[0] == [T.one, -2*T.one, T.one]+[T.zero]*4
    for n, variable in enumerate([b, e, r], start=1):
        substitute(F, variable, jets(F, n))
    assert all(not jets(F, n) for n in range(1, 4))
    eqs = [jets(F, n).as_expr() for n in range(4, 8)]
    variables = c.as_expr(), d.as_expr()
    assert all(p.free_symbols <= set(variables) for p in eqs)
    degrees = [s.Poly(p, *variables).total_degree() for p in eqs]
    assert degrees == [2, 3, 4, 4]
    G = s.groebner(eqs, *variables, extension=s.I)
    print("orders 4-7:", degrees, G)
    assert list(G) == [1]


if __name__ == '__main__':
    pade()
    eliminate()
