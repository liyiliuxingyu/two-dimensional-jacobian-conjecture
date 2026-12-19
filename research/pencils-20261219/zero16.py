"""Q210l. Zero critical branch, fourth layer."""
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
    S = d*X+r+j*B*(1-B)+C+(1-B)*H
    F = ((2*S-X**2)*(theta(S)-X*theta(X)) - 3*S**2
         + S*(d+6*X**2-3*X) - 2*d*X**2-r*d-3*X**4+3*X**3-r*X)
    relation = d**2-2*(j+r)/5
    f0, M0 = parity(F, 0), parity(X*F, 1)
    base = (F-f0-parity(F, 1)).rem(relation)
    f = f0+K.from_dict({e: c for e,c in base.items() if (e[0]+e[1])%2 == 0})
    M = M0+K.from_dict({e: c for e,c in (X*base).items() if (e[0]+e[1])%2 == 1})
    assert not cut(base, 1)
    for e,a in (f-3*C).items():
        assert not cut(K.from_dict({e:a}), 1+e[6]+e[7])
    for name in ("C","U"):
        assert not cut(unscaled(f-3*C,name),0)
        assert not cut(unscaled(M,name),0)
    assert not cut(unscaled(M.rem(Q),"U"),1)
    assert not cut(M-Q*(Q*Z+2*H-2*V+B**2*(4*H+2*V)-3*B*H**2)
                   -13*j**2*(B**5-B**3)-r**2*B,2)
    c1 = cut(-sub(f,K.zero,K.zero).rem(relation)/3,2)
    A = M.compose(C,c1).rem(relation).rem(Q)
    residual = (14*d*j + 5*d*r**2/3 - 6*d*r + 2*H**2*B
                - 2*H*j/3 + 4*H - r**2*B)
    assert not cut(A-residual,3)
    print("Q210l: low layer and precision four modulo Q OK")


if __name__ == "__main__":
    checks()
