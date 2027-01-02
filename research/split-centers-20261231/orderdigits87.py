"""Exact tests of G5635--G5638 on artificial formal series."""
from math import gcd
from sympy import Poly, resultant, symbols

X,Y,U,Z = symbols("X Y U Z")

def evaluate(F, p, E):
    x = Poly(X, X)
    out = Poly(0, X)
    for (i, j), coeff in Poly(F, U, Y).terms():
        out += coeff * x**(i*E) * p**j
    return out

def order(p):
    assert p
    return p.terms()[-1][0][0]

def check(E, exponents, L):
    h = gcd(E, *exponents)
    assert 1 < h <= E and gcd(L,h) == 1 and L > max(exponents)
    d = E//h
    R = sum(Z**(i//h) for i in exponents)
    P0 = Poly(R.subs(Z, X**h), X)
    P = P0 + Poly(3*X**L-X**(L+1), X)
    H = resultant(Z**d-U, Y-R, Z)
    assert Poly(H,Y).LC() == 1 and Poly(H,Y).degree() == d
    assert evaluate(H,P0,E).is_zero
    HP = evaluate(H,P,E)
    b = order(HP)
    # First contact with every different formal rotation, by its exponents.
    expected = L + sum(min(i for i in exponents if (r*i)%E)
                       for r in range(1,d))
    assert b == expected and b%h == L%h
    mu = min(exponents)
    period = E//gcd(E,mu)
    F = Y**period - U**(mu*period//E)
    residues = []
    for i in range(d):
        r, j = divmod(i,period)
        A = F**r * Y**j
        v = order(evaluate(A,P0,E))
        v1 = order(evaluate(A,P,E))
        assert v == v1 and v%h == 0
        if r:
            assert v > i*mu
        residues.append(v%E)
    # Mixtures of H^j with coefficients containing cancellations.
    values = []
    for j in range(h):
        k = (d-1)//period
        part = evaluate(F**k,P,E) * HP**j
        part *= Poly(X**(E*(h-j)), X)
        assert order(part)%h == (j*L)%h
        values.append(part)
    assert len({order(f)%h for f in values}) == h
    assert order(sum(values, Poly(0,X))) == min(map(order,values))
    print("E h d L ord(H) =", E,h,d,L,b,"residues =",residues)

check(19,(19,),23)
check(27,(9,15),22)
check(45,(15,21,24),29)
check(63,(21,30),40)
print("All rotation and cancellation tests passed.")
