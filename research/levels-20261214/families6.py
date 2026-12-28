"""Exact polynomial tests for G47-49 and finite arithmetic checks for G50-52."""
from math import gcd
from itertools import product
from sympy import symbols, cancel, diff, expand

if not __debug__:
    raise RuntimeError("Assertions are required")
p, q, t, kappa = symbols("p q t kappa")
x, y = symbols("x y")


def jac(a, b):
    return diff(a, p)*diff(b, q)-diff(a, q)*diff(b, p)


for m in (2, 3, 4, 5):
    a, b, c = t**m + t, t**(m-1) + 2, 1 - 3*t**m
    A, B, C = [cancel(q**m*h.subs(t, p/q)) for h in (a, b, c)]
    w = a*b.diff(t)-a.diff(t)*b
    W = cancel(w.subs(t, p/q)*q**(2*m-2))
    assert expand(jac(A, B)+m*W) == 0
    # Solve the line and parameter-derivative equations in Q(kappa,p,q).
    rhs = kappa*q**(2-m)-c.diff(t)
    X = cancel(((-c*b.diff(t)-b*rhs)/w).subs(t, p/q))
    Y = cancel(((a*rhs+c*a.diff(t))/w).subs(t, p/q))
    S = A*x + B*y + C
    for term in (S, S.diff(p)-kappa*q, S.diff(q)+kappa*p):
        assert cancel(term.subs({x: X, y: Y})) == 0
    assert cancel(jac(X, Y)*W-(m-2)*kappa**2) == 0
    # On H=0 the section in G47 has the same value in both charts.
    poly = t**m + x*t + y
    dual = cancel(t**m * poly.subs(t, 1/t))
    patch = q**(m-2)*poly.diff(t).subs(t, p/q) + p**(m-2)*dual.diff(t).subs(t, q/p)
    assert cancel(patch.subs(y, -(p/q)**m - x*p/q)) == 0
print("G47-49: four homogeneous chart, Wronskian and rational Jacobian tests.")

cases = 0
for m in range(4, 101):
    for l in range(1, 61):
        for e in range(2, m-1):
            if gcd(l, m-2) == 1:
                assert l*(e-1) % (m-2)
                cases += 1
print("G47: coprime exclusion checks:", cases)
count = 0
for wi, wj, ei, ej, c, slack in product(range(2, 9), range(2, 9), range(4),
                                        range(4), range(6), range(4)):
    m = 1 + slack + wi + wj + ei + ej
    for partial in range(ej+1):
        cost = ei+c*wj+partial-(m-wi)
        if cost >= 0:
            assert c >= 2
            assert (c-1)*wj == 1+slack+ej-partial+cost
            assert wi <= m-3
            count += 1
assert (1+1-2) == 0  # genus 0, one end and one unramified contact
print("G50-52: admissible two-component numerical data:", count)
