"""Prove simultaneous real nonsingular zeros with integer interval arithmetic.

Only approximate() uses mpmath. Its outputs are arbitrary integer proposals.
All acceptance tests in certify() use exact Python integers and intervals.
"""
from pathlib import Path
import mpmath as mp

if not __debug__:
    raise RuntimeError("Run without -O or PYTHONOPTIMIZE")

S = 10**80
R = 10**44  # radius in grid units = 10^-36
N = 11


class Interval:
    """[l/S, h/S]. Division is only by positive integers."""
    __slots__ = ("l", "h")

    def __init__(self, l, h=None):
        self.l, self.h = l, l if h is None else h
        assert type(self.l) is type(self.h) is int and self.l <= self.h

    def __add__(self, b):
        if type(b) is int:
            return Interval(self.l + S*b, self.h + S*b)
        return Interval(self.l + b.l, self.h + b.h)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.h, -self.l)

    def __mul__(self, b):
        if type(b) is int:
            if b < 0:
                return (-self)*(-b)
            return Interval(self.l*b, self.h*b)
        p = [u*v for u in (self.l, self.h) for v in (b.l, b.h)]
        return Interval(min(p)//S, -((-max(p))//S))

    __rmul__ = __mul__

    def __truediv__(self, b):
        assert type(b) is int and b > 0
        return Interval(self.l//b, -((-self.h)//b))

    def norm(self):
        return max(abs(self.l), abs(self.h))


class Rect:
    """Complex rectangle, only used for the derivative on the polydisc."""
    def __init__(self, real, imag):
        self.real, self.imag = real, imag

    def __add__(self, other):
        if type(other) is int:
            return Rect(self.real + other, self.imag)
        return Rect(self.real + other.real, self.imag + other.imag)

    __radd__ = __add__

    def __neg__(self):
        return Rect(-self.real, -self.imag)

    def __mul__(self, b):
        if type(b) is int or isinstance(b, Interval):
            return Rect(self.real*b, self.imag*b)
        return Rect(self.real*b.real + (-(self.imag*b.imag)),
                    self.real*b.imag + self.imag*b.real)

    __rmul__ = __mul__

    def __truediv__(self, n):
        return Rect(self.real/n, self.imag/n)

    def norm(self):
        return self.real.norm() + self.imag.norm()


def jets(a, one):
    """c_1,...,c_13 and the 11 by 11 differential of c_1,...,c_11."""
    def power(h, m):
        d = [one]
        for k in range(1, m+1):
            d.append(sum((((h+6)*j-6*k)*a[j-2]*d[k-j]
                          for j in range(2, min(12, k)+1)), one*0)/(6*k))
        return d

    f, g = [one*0]*32, [one*0]*28
    for j, (num, den) in enumerate(((1, 1), (-9, 10), (3, 8), (-1, 16))):
        h = 9-4*j
        for k, v in enumerate(power(h, 31-8*j)):
            f[k+8*j] += v*num/den
        for k, v in enumerate(power(h-6, 27-8*j)):
            g[k+8*j] += v*(num*h)/(den*6)
    return f[19:], [[g[i-j] for j in range(2, 13)] for i in range(19, 30)]


def approximate(row):
    with mp.workdps(94):
        x = mp.matrix([mp.mpf(v) for v in row])
        for _ in range(6):
            f, j = jets(x, mp.mpf(1))
            x -= mp.lu_solve(j, f[:N])
        y = mp.inverse(mp.matrix(jets(x, mp.mpf(1))[1]))
        return ([int(mp.nint(z*S)) for z in x],
                [[int(mp.nint(z*S)) for z in line] for line in y.tolist()])


def certify(center, matrix):
    assert len(center) == len(matrix) == N and all(len(r) == N for r in matrix)
    assert min(abs(center[i]) for i in (0, 1)) > 4*R
    box = [Rect(Interval(p-R, p+R), Interval(-R, R)) for p in center]
    f0, _ = jets([Interval(p) for p in center], Interval(S))
    f, j = jets(box, Rect(Interval(S), Interval(0)))
    val = f[12].real
    assert val.l > 0 or val.h < 0  # c_13
    for i, row in enumerate(matrix):
        y = [Interval(p) for p in row]
        shift = sum(y[k]*f0[k] for k in range(N))
        assert 8*shift.norm() < R
        assert 8*abs(row[-1]) < R*10**60  # every |delta| <= 10^-60
        norm = 0
        for col in range(N):
            entry = int(i == col) + (-sum(j[k][col]*y[k] for k in range(N)))
            norm += entry.norm()
        assert 8*norm < S
    return abs(center[0]), min(abs(val.l), abs(val.h))


if __name__ == "__main__":
    rows = Path(__file__).with_name("seeds.txt").read_text(encoding="ascii").splitlines()
    labels, gaps = [], []
    for i, row in enumerate(rows, 1):
        assert len(row.split()) == N
        a, gap = certify(*approximate(row.split()))
        assert all(abs(a-b) > 2*R for b in labels)
        labels.append(a)
        gaps.append(gap)
    assert len(labels) == 88
    print(len(labels), "disjoint absolute a2 ranges, simple real roots, a3 and c13 nonzero")
    print("Uniform complex perturbation in c11, modulus <= 10^-60 verified.")
    print("Lower bound on |c13| in units of 10^-80:", min(gaps))
