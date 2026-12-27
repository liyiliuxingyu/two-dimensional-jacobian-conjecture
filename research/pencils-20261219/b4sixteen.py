"""G211i-k. Exact coefficient checks for row 29, b=4, distinct centres."""
from sympy import QQ_I as K, groebner, ring, symbols

if not __debug__:
    raise RuntimeError("Assertions required")


def leading_coefficients():
    t, a, b, c, d = symbols("t a b c d")
    p, T, R = t*t+a*t+b, t*t+c*t+d, t*(t-1)
    top = (3*T*R*p.diff(t)-(2*T.diff(t)*R+T*R.diff(t))*p).expand()
    ideal = groebner([top.coeff(t, j) for j in range(1, 5)], a, b, d, c)
    for g in (3*a-2*c+1, 9*b+(c+1)**2-6*d, (c+1)**3*(4*c*c+8*c+85),
              (c+1)*(18*d-(c+1)*(4*c-5)),
              27*d**2-c**4+2*c**3+12*c**2+14*c+5):
        assert ideal.reduce(g.expand())[1] == 0
    print("G211i: leading-coefficient eliminants OK")


i = K(0, 1)
S, t, *X = ring("t "+" ".join("x%d" % k for k in range(28)), K)
p = t*t+(-1+3*i)*t-(3+6*i)/K(4)
T = t*t+(-1+9*i/K(2))*t-(18+9*i)/K(4)
R = t*(t-1)
s = p.subs(t, 0)
v = s*(t-1)


def poly(start, n):
    return sum(x*t**k for k, x in enumerate(X[start:start+n]))


def der(x):
    return x.diff(t)


def at(x, a, r=0):
    for _ in range(r):
        x = der(x)
    return x.subs(t, a)


def coeff(k, x):
    return x.coeff_wrt(t, k)


def pair(x):
    y = x.rem(T)
    return [coeff(j, y) for j in range(2)]


def substitute(x, values):
    for a, b in zip(X, values):
        x = x.compose(a, S(b))
    return x


def solve(eq, n):
    """Gauss over QQ(i); also check each input and all back-substitutions."""
    assert len(eq) == n
    pivots = {}
    for g in eq:
        row = [g.coeff(x) for x in X[:n]]+[g.coeff(1)]
        assert g == sum(x*b for x, b in zip(X[:n], row))+row[-1]
        for j in range(n):
            if not row[j]:
                continue
            if j in pivots:
                row = [a-row[j]*b for a, b in zip(row, pivots[j])]
            else:
                pivots[j] = [a/row[j] for a in row]
                break
    assert len(pivots) == n
    answer = [K.zero]*n
    for j in reversed(range(n)):
        answer[j] = -pivots[j][-1]-sum(a*b for a, b in zip(pivots[j][j+1:], answer[j+1:]))
    assert all(not substitute(g, answer) for g in eq)
    print("QQ(i) rank", n, "back-substitution OK")
    return answer


def jac(j, k, f, g):
    return (T*R*(k*der(f)*g-j*f*der(g))
            + ((j-2*k)*der(T)*R+(2*j-3*k)*T*der(R))*f*g)


def rev(g, n):
    # In the output polynomial, t denotes z.
    assert g.degree(t) <= n
    return sum(coeff(j, g)*t**(n-j) for j in range(n+1))


def row29():
    # N=N_1, O=N_0, P=P_2, L=P_1, H=P_0.
    N, O, P, L = poly(0, 5), poly(5, 7), poly(12, 7), poly(19, 9)
    C = solve(pair(2*p*(X[0]+t*X[1])-v), 2)
    c = C[0]+C[1]*t
    u = N+c*c
    eq = [at(N, 0)+3, at(O, 0)-2, at(P, 0)+3*s, at(L, 0)-5*s,
          at(N+O, 0, 1), at(4*p+3*v+2*P+L, 0, 1),
          at(15*p-9*v+3*P-3*L, 0, 1)-9*s*at(N, 0, 1),
          at(N, 1), at(O, 1), at(O, 1, 1), at(P, 1),
          at(L, 1), at(L, 1, 1), at(L, 1, 2)-2*s*at(N, 1, 1),
          at(P, 1, 1)-2*at(p, 1)*at(N, 1, 1),
          *pair(O+c*u), *pair(P-p*(2*u+c*c)), *pair(L-2*p*c*u),
          *pair(der(p)*(-c**3+2*c*u)+der(v)*(c*c-u)-c*der(P)+der(L)),
          X[11]]
    M6 = jac(4, 3, p, S.one)
    M5 = jac(3, 3, v, S.one)
    M4 = jac(2, 3, P, S.one)+jac(4, 1, p, N)
    M3 = jac(1, 3, L, S.one)+jac(3, 1, v, N)+jac(4, 0, p, O)
    assert M6 == S(135*i/K(16)) and M5.degree(t) == 4
    assert M4.degree(t) <= 8 and M3.degree(t) <= 10
    B, A, C3 = rev(M5, 4), rev(M4, 8), rev(M3, 12)
    U0 = -coeff(0, B)/(2*M6)
    U1 = -coeff(1, B)/(2*M6)
    U = U0+U1*t
    test = (M6*U+B)*U**2+A*U+C3
    eq.extend(coeff(j, test) for j in range(4))
    values = solve(eq, 28)
    P, L, N, O, u, A, C3 = [substitute(g, values) for g in (P, L, N, O, u, A, C3)]

    U2 = (coeff(2, C3)/U0**2-coeff(2, B))/(2*M6)
    U += U2*t**2
    H = poly(0, 11)
    M2 = jac(0, 3, H, S.one)+jac(2, 1, P, N)+jac(3, 0, v, O)
    assert M2.degree(t) <= 12
    C2 = rev(M2, 16)
    eq2 = [at(H, 0)+2*s, at(p+v+P+L+H, 0, 1), at(p+v+P+L+H, 0, 2),
           at(H, 1), at(H, 1, 1), at(H, 1, 2)-2*at(p, 1)*at(N, 1, 1)**2,
           *pair(H-p*u*u),
           *pair(der(H)+der(p)*(u*u-c*c*u)+der(v)*c*u-der(P)*u), X[10]]
    Hvalues = solve(eq2, 11)
    test = (M6*U+B)*U**3+A*U**2+C3*U+C2
    assert all(not coeff(j, test) for j in range(4))
    obstruction = substitute(coeff(4, test), Hvalues)
    assert obstruction == S((18561457569-16787774007*i)/K(7325340800))
    print("G211k: [z^4] W^2 G =", obstruction)


if __name__ == "__main__":
    leading_coefficients()
    row29()
