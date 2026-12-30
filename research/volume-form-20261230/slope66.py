"""Exact first-slope checks.  The examples test forms, not Keller pairs."""
from fractions import Fraction as F

from sympy import Poly, cancel, diff, expand, symbols

A, Y, t, W, Q, S, f = symbols("A Y t W Q S f")
# Verify the shifted chart using rational functions and its exact exterior form.
def det(u, v, x, y):
    return diff(u, x)*diff(v, y)-diff(u, y)*diff(v, x)


def top(P, w, q, x, y):
    terms = Poly(P, x, y).terms()
    height = max(w*i + q*j for (i, j), _ in terms)
    return height, sum(c*x**i*y**j for (i, j), c in terms if w*i+q*j == height)


def model(a, ell, repeated):
    m = 2*a+1
    k = m*ell-2
    e = a*ell-1
    N = m*e+1
    assert k > 1 and N == k*a and e > 0
    D = (t-2)**a if repeated else t**a+t+2 if a>1 else t-2
    D = Poly(D, t)
    P = 3*S**ell + (S if ell > 1 else 0)
    beta = -D(0)*P.diff(S).subs(S, 0)
    F0 = f-P
    H = D.as_expr().subs(t, F0)
    w0, q0 = F0*H**2/S**2, S/H
    assert cancel(det(w0, q0, S, f) + H/S**2) == 0
    assert top(H, 1, ell, S, f) == (e+1, expand((f-3*S**ell)**a))
    F1 = W*Q**2-beta*Q
    DS = D.as_expr().subs(t, F1)
    J = cancel(H.subs(S, Q*DS).subs(f, F1)/DS)
    assert Poly(J, Q).degree() == N
    assert Poly(J, Q).LC() == (-3)**a*W**(a*e)
    # t = Q/J has reduced numerator Q and denominator J.
    assert expand(J.subs(Q, 0)) == 1
    # After scaling W=A^m, Q=A^-a Y, the coefficient m is omitted.
    U = expand(A**a*J.subs({W:A**m, Q:A**(-a)*Y}))
    powers = [(term.as_powers_dict()[A], term.as_powers_dict()[Y], term)
              for term in U.as_ordered_terms()]
    height = max(k*i+j for i, j, term in powers)
    edge = sum(term for i, j, term in powers if k*i+j == height)
    assert height == N and expand(edge - (A-3*Y**k)**a) == 0
    assert m*ell == k+2
    print("chart", a, ell, int(repeated), "k", k, "N", N, "terms", len(powers))


def hits(m, e, k, c, tau, sigma, L):
    r = F(c, k)
    N = m*e+1
    h = m*L*r
    if (m*L+tau) % k != 0 or (N-sigma) % k != 0:
        return False
    if tau:
        Z = (1+(N+1)*r)*tau + h*(1+sigma)
        hitf = ((1+2*r)*tau+2*h)/Z
        hitw = m*tau/Z
        if hitf.denominator != 1 or hitw.denominator != 1:
            return False
        assert hitf == 1 and sigma == 0 and e*tau == L
    elif sigma:
        return False
    d = (m*L+tau)//k
    step = (1+(N+1)*r)*d-h*(1+(N-sigma)//k)
    if step <= 0 or (m*d/step).denominator != 1:
        return False
    assert c == 1 and sigma == 0
    return True


def finite_grid():
    checked, accepted = 0, [0, 0]
    for a in range(1, 7):
        m = 2*a+1
        for e in range(1, 13):
            for k in range(2, 38):
                for j in range(-k//2, 2):
                    c = a*k+m*j
                    if c <= 0:
                        continue
                    N = m*e+1
                    for tau in range(4):
                        for L in range(1, 13):
                            if (m*L+tau) % k:
                                continue
                            for sigma in range(N % k, min(N+1, 3*k), k):
                                checked += 1
                                if hits(m, e, k, c, tau, sigma, L):
                                    accepted[int(tau > 0)] += 1
    assert min(accepted) > 0
    print("grid after congruences", checked, "retained", *accepted)


if __name__ == "__main__":
    for data in [(1, 2, False), (1, 3, False), (2, 1, True),
                 (2, 2, False), (3, 1, False), (3, 1, True)]:
        model(*data)
    finite_grid()
    print("Exact checks passed.")
