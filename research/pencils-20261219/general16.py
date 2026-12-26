"""G210 and Q210. Sparse QQ checks directly from (160a)."""
from sympy import QQ, Poly, cancel, ring, symbols

if not __debug__:
    raise RuntimeError("Assertions required")

names = "B d r j A W C U H V Z N P D T".split()
K, B, d, r, j, A, W, C, U, H, V, Z, N, P, D, T = ring(" ".join(names), QQ)
Q = 1 + B**2


def parity(F, odd):
    indices = [names.index(v) for v in "BdHVZ"]
    return K.from_dict({e: c for e, c in F.items()
                        if sum(e[i] for i in indices) % 2 == odd})


def v2(c):
    p, q = int(c.numerator), int(c.denominator)
    return (p & -p).bit_length() - (q & -q).bit_length()


def defect(X, S, theta):
    return ((2*S-X**2)*(theta(S)-X*theta(X)) - 3*S**2
            + S*(d+6*X**2-3*X) - 2*d*X**2-r*d-3*X**4+3*X**3-r*X)


def base():
    # The top constraint is imposed identically in one free rational parameter.
    q = symbols("q")
    n = 3*(q-1)**2/(2*q-1)**2
    p = 3*q/(1+q)
    t = (2*n-3)*(1-p)/(2-n)
    F = defect(1+B, P*B + D*B**2 + d*(1+T*B) + r,
               lambda x: N*B*x.diff(B) + d*x.diff(d) + 2*r*x.diff(r))
    terms = Poly(F.as_expr(), *symbols("B d r")).terms()
    coeff = {i: cancel(c.subs(dict(zip(symbols("N P D T"), [n, p, q, t]))))
             for i, c in terms}
    assert {i for i, c in coeff.items() if c != 0} == {
        (1, 0, 0), (2, 0, 0), (2, 1, 0), (3, 1, 0),
        (1, 0, 1), (1, 2, 0), (2, 0, 1), (2, 2, 0), (1, 1, 1), (0, 0, 2)}
    a = coeff[1, 0, 0]
    assert not cancel(a-(n-3)*(1-p))
    assert not cancel(coeff[2, 0, 0]-a-3*q**3*(q-2)/((1+q)**2*(2*q-1)))
    assert not cancel(coeff[1, 0, 1]-2*((n-1)*p-n+2))
    assert not cancel(coeff[1, 2, 0]-(2*n-1)*t)
    assert not cancel(coeff[1, 1, 1]-2*n*t)
    assert coeff[0, 0, 2] == 1
    print("G210a: base, a01, a02-a01, a21, a31, R^2 OK")


def residual(X, S, n, thetaA, eliminate):
    # For M directly write C_old=C-BH and theta(C_old)=2U-theta(BH).
    thetaB, thetaH = n*B+Z, H+2*V

    def theta(x):
        return (thetaB*x.diff(B) + d*x.diff(d) + 2*r*x.diff(r)
                + 2*j*x.diff(j) + thetaA*x.diff(A)
                + 2*U*x.diff(C) + thetaH*x.diff(H))

    S += C+H-B*H if eliminate else C+H
    F = defect(X, S, theta)
    G = parity(X*F, 1) if eliminate else parity(F, 0)
    G = K.from_dict({e: c for e, c in G.items() if sum(e[4:11])})
    if eliminate:
        return G - Q*(Q*Z+3*H-thetaH+B**2*(3*H+thetaH))
    return G - 3*(C+B*H)


def first(i):
    n = 3+8*N
    p, q = (2*P, 2*D) if i == 1 else (2+4*P, 2+4*D)
    X = 1+B+A
    S = p*B+q*B**2+d*(1+T*B)+r+X*A-(i-1)*2*B*A
    counts = []
    for odd in [0, 1]:
        F = residual(X, S, n, 2*W, odd)
        if odd:
            F -= Q*B*((p-2)*A+(i-1)*4*W)
        for e, c in F.items():
            # Reserve one factor contributing L-offset. All other factors
            # among d,r,A,W,C,U,H,V,Z have value strictly above one.
            offset = min([k for k, a in zip((i, i, 1, 1, 1, 1, 0), e[4:11]) if a])
            count = sum(e[1:11])
            strict = count > 1 or (odd and (e[6]+e[7]))
            assert v2(c) + count-1-offset + bool(strict) >= odd, (i, odd, e, c)
        counts.append(len(F))
    print(f"G210a: L <= y+{i}, f/M error monomials", *counts)


def lifted(t):
    f = 2**(t-1)
    n = 3+2*f*N
    p, q, u = QQ(6, 5)+f*P, QQ(2, 3)+f*D, QQ(3, 5)+f*T
    X = 1+B+A
    S = p*B + q*B**2+d*(1+u*B)+r + X*A-2*B*A+2*A**2+2*d*A
    a21 = 2*r*((n-1)*p-n+2) + (2*n-1)*u*d**2
    counts = []
    for odd in [0, 1]:
        F = residual(X, S, n, W-2*A, odd)
        if odd:
            F -= Q*(B*(2+A)*W+A*H)-7*A*B*a21/3
        weights = [0, 1, QQ(t-1, 2), 0, 1, t-2, t-2+odd, t-2+odd,
                   t-2, t-2, t-1]
        for e, c in F.items():
            assert sum(e[4:11])
            assert v2(c)+sum(a*b for a, b in zip(e, weights)) >= t-1+odd, (t, odd, e, c)
        counts.append(len(F))
    print(f"G210b: t={t}, f/M error monomials", *counts)


def zero():
    n, p, q, u = 3+N, P, D, T-3
    g = -5*r/9-65*d**2/6
    X = 1+B+g
    S = p*B+q*B**2+d*(1+u*B)+r+X*g+(2*r/3+25*d**2)*B
    F = defect(X, S, lambda x: n*B*x.diff(B)+d*x.diff(d)+2*r*x.diff(r))
    F -= F.subs(d, 0).subs(r, 0) + 12*d*(B**2+B**3)+r**2
    for e, c in F.items():
        i, k, v = e[1], e[2], v2(c)
        if sum(e[11:]):
            assert i+k > 0 and v+i+k >= 1
        else:
            exceeds_delta = i >= 1 and i+k > 1 and v+i+k >= 3
            exceeds_R = k >= 2 and v+i+k >= 2 and (i+k > 2 or v > 0)
            assert exceeds_delta or exceeds_R, (e, c)
    print("G210c: zero shift error monomials", len(F))


def new():
    X = 1+B
    S = 6*B/5+2*B**2/3+d*(1+3*B/5)+r+j*B*(1-B)
    F = defect(X, S, lambda x: 3*B*x.diff(B)+d*x.diff(d)+2*r*x.diff(r)+2*j*x.diff(j))
    F = F.rem(d**2-2*j/3+14*r/15)
    assert F == (-32*B**2/25 + d*(16*B**3/5+144*B**2/25+18*r*B/5)
                 + j*d*(-54*B**3/5-29*B**2/5+7*B)
                 + j**2*(13*B**4-20*B**3+7*B**2)
                 + j*(-14*r*B**2+8*r*B-20*B**4/3-8*B**3/15+56*B**2/5)
                 + r**2 + 224*r*B**2/75)
    M = parity(X*F, 1)
    assert M.rem(Q) == (d*(-12*j-18*r/5-64/25)
                        + B*(26*j**2+22*j*r-52*j/3+r**2-224*r/75+32/25))
    counts = []
    for odd in [0, 1]:
        G = residual(X, S, 3, 0, odd)
        if odd:
            G += 3*B*Q*H**2
        # Reserve a factor C, U, Z (>L-1 for M and Z, >L-2 else)
        # or H, V (>L-2). Each remaining small factor is >1.
        for e, c in G.items():
            assert not sum(e[4:6]) and sum(e[6:11])
            offset = 1 if e[10] or (odd and e[6]+e[7]) else 2
            assert v2(c)+sum(e[1:11])-1-offset >= odd-1, (odd, e, c)
        counts.append(len(G))
    print("Q210: shifted base, exact remainder OK; f/M error monomials", *counts)


if __name__ == "__main__":
    base()
    first(1)
    first(2)
    lifted(4)
    lifted(5)
    zero()
    new()
