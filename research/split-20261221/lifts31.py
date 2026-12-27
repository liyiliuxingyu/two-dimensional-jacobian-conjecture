"""Exact toy projections for (678). They do not assume a Keller pair."""
from math import gcd
from sympy import symbols, expand, Poly, diff, factor, cancel, discriminant, resultant

T, y, u, w, Y, z = symbols("T y u w Y z")
def top(expr):
    a, b = cancel(expr).as_numer_denom()
    p, q = Poly(a, Y), Poly(b, Y)
    return p.degree()-q.degree(), factor(p.LC()/q.LC())

def check(q, case):
    s = u-w**q
    if case == (1, 1):
        H, R = T*y**2, y+1/T
        L = (T*s-1)**2-T*w
        d0, lead, disc = 1, T*(q*q*z**2*T-1), 1
        inv = s-1/T
    elif case == (1, 2):
        H, R = T**2*y**2, y
        L = T**2*s**2-w
        d0, lead, disc = 1, q*q*z**2*T**2-1, 4*q*q*z**2
        inv = s
    else:
        H, R = T*y**2, y**2+y
        L = (T*s-w)**2-T*w
        d0, lead, disc = 2, (q*z*T+1)**2, -4*q*z
        inv = s-w/T
    U = H**q+R
    assert cancel(L.xreplace({u: U, w: H})) == 0
    assert cancel(inv.xreplace({u: U, w: H})-y) == 0
    assert Poly(L, u).LC() == Poly(L, w).LC() == T**2
    assert Poly(L, T).degree() == 2
    # Test elimination independently of the recovered parameter.
    a = (w-H).as_numer_denom()[0]
    b = (s-R).as_numer_denom()[0]
    ratio = factor(resultant(a, b, y)/L)
    assert ratio.free_symbols <= {T} and ratio != 0
    I = d0-2*(q-1)
    assert gcd(I, 2) == case[0]
    psi = {u: Y**(2*q), w: Y**2+z*Y**I}
    E, F = top(L.xreplace(psi))
    assert E == 2*d0 and expand(F-lead) == 0
    G, D = top(discriminant(L, T).xreplace(psi))
    assert G == (4 if d0==1 else 6) and expand(D-disc) == 0
    J = diff(U,T)*diff(H,y)-diff(U,y)*diff(H,T)
    assert Poly(cancel(J), y).degree() == 2*q-1+I
    if q == 3:
        print(case, "I", I, "L*", F, "disc*", D, "Q", 2*q-1+I)
    # Leading coefficient disappears only for the single moving root.
    assert (expand(F.subs(T, 0)) == 0) == (case == (1, 1))

for exponent in range(3, 11):
    for kind in ((1, 1), (1, 2), (2, 1)):
        check(exponent, kind)
print("24 two-sheet projections checked by elimination, discriminants and Jacobian minors.")
print("No V or Keller condition in these examples.")
