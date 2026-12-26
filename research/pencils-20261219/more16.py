"""Q210h-k. Two eliminations in the ramified odd critical branch."""
from sympy import QQ, ring

if not __debug__:
    raise RuntimeError("Assertions required")

names = "B d r j Z H C U V Z1 V1".split()
K, B, d, r, j, Z, H, C, U, V, Z1, V1 = ring(" ".join(names), QQ)
Q = 1+B**2
weights = [0, 1, 1, 1, 2, 1, 2, 2, 1, 2, 1]


def cut(g, w):
    keep = {}
    for e, c in g.items():
        p, q = int(c.numerator), int(c.denominator)
        val = (p & -p).bit_length()-(q & -q).bit_length()
        if val+sum(a*b for a, b in zip(weights, e)) <= w:
            keep[e] = c
    return K.from_dict(keep)


def parity(F, n):
    indices = [names.index(v) for v in ("B", "d", "Z", "H", "V", "Z1", "V1")]
    return K.from_dict({e: c for e, c in F.items()
                        if sum(e[i] for i in indices) % 2 == n and sum(e[4:])})


def theta(S):
    return sum(S.diff(x)*y for x, y in zip((B,d,r,j,Z,H,C,V),
               (3*B+Z,d,2*r,2*j,3*Z+2*Z1,H+2*V,2*U,V+2*V1)))


def sub(g, a, b):
    return g.compose(C, a).compose(U, b)


def unscaled(g, index):
    # Remove one occurrence; keep the coefficient, including its 2-adic order.
    k = names.index(index)
    return K.from_dict({e[:k]+(e[k]-1,)+e[k+1:]: c for e, c in g.items() if e[k]})


def checks():
    X = 1+B
    S = 6*B/5+2*B**2/3+d*(1+3*B/5)+r+j*B*(1-B)+C+(1-B)*H
    F = ((2*S-X**2)*(theta(S)-X*theta(X)) - 3*S**2
         + S*(d+6*X**2-3*X) - 2*d*X**2-r*d-3*X**4+3*X**3-r*X)
    f, M = parity(F, 0), parity(X*F, 1)
    # C stands for C' in the notation of the text; U=theta(C)/2.
    assert not cut(f-3*C, 1)
    for x in C, U:
        assert not cut((f-3*C).diff(x), 0)
        assert not cut(M.diff(x), 0)
    assert not cut(M.diff(U).rem(Q), 1)
    for name in ("C", "U"):
        assert not cut(unscaled(f-3*C, name), 0)
        assert not cut(unscaled(M, name), 0)
    assert not cut(unscaled(M.rem(Q), "U"), 1)
    # Verify the initial estimate before assigning higher weights to C and U.
    for e, a in (f-3*C).items():
        assert not cut(K.from_dict({e:a}), 1+e[6]+e[7])
    assert not cut(M-Q*(Q*Z+2*H-2*V+B**2*(4*H+2*V)-3*B*H**2), 2)
    c1 = cut(-sub(f, K.zero, K.zero)/3, 2)
    u1 = cut(theta(c1)/2, 2)
    c2 = cut(c1-sub(f, c1, u1)/3, 3)
    assert not cut(f.subs(C, 0).subs(U, 0)+3*c1, 2)
    print("Low layer and C1, U1, C2 sizes", len(c1), len(u1), len(c2))
    relation = d**2-2*j/3+14*r/15
    P = cut(sub(M, c1, u1).rem(relation), 3)
    quotient, residue = P.div(Q)
    A0 = 20*H/3+62*B*H**2/45+106*H*j/3
    A1 = 5*d*H**2-54*H*j-6*H*r-14*H/3+13*j*Z/5-43*B*H**2/9-B*H*Z-26*Z/225
    assert not cut(residue-A0, 3)
    assert not cut(quotient.rem(Q)-A1, 3)
    print("Second layer modulo Q^2 OK")
    D = sub(M, c2, u1).rem(relation).rem(Q)
    residual = (-406*d*H*j*B/45+2036*d*H*B/225-50*H**2*j*B/81
                +70*H**2*r*B/81+2266*H**2*B/675-14*H*j/9
                -1154*H*B*Z/375+44*H/15-734*j*Z/75+776*V/405)
    assert not cut(D-residual, 4)
    print("Last layer modulo Q OK")


if __name__ == "__main__":
    checks()
