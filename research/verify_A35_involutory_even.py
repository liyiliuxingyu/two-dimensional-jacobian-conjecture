"""Verify the algebra of the involutory even-subgroup obstruction.

Requires Python 3 and SymPy. Optional argument: path to the unpacked project
containing finite_a35/exact-3_5.json, to rederive R13 and R14.
"""
import hashlib
import sys
from pathlib import Path

import sympy as sp


def check_words(root=None):
    r13 = (-6,-5,-4,-2,4,-6,-5,-4,2,4,5,6,-4,2,4,5)
    r14 = (-6,-5,-4,-2,4,5,6,-5,-6,-5,-4,2,4,5,6,5)
    if root:
        path = root / 'finite_a35/exact-3_5.json'
        assert hashlib.sha256(path.read_bytes()).hexdigest() == (
            '8b753a448f45f52e4b93a7c663076ed58dcfbde06cc4e469502398d335341258')
        sys.path.insert(0, str(root))
        from finite_35_quotients.verify_s6 import signed_relations
        words, _ = signed_relations(path, 9)
        assert words[12:14] == [r13, r14]
    e, d, u = (6,), (5,), (4, 2, 4)
    t, v = d + u, d + u + d
    assert tuple(map(abs, r13)) == e + t + e + v + e + t[::-1]
    assert tuple(map(abs, r14)) == (e + v + e + d) * 2


def odd_characteristic():
    y, s = sp.symbols('y s')
    half = sp.Rational(1, 2)
    x = half
    T = y**2
    P = lambda w: 16*w**2 - 12*w + 1
    # Monic triangular reductions in Z[1/2][y,s]. In particular this exact
    # algebra remains valid upon specialization to every odd characteristic.
    def reduce(poly):
        first = sp.rem(sp.expand(poly), s**2 + y**2 - 3*half**2, s)
        return sp.rem(first, P(y**2)/16, y).expand()
    def zero(vector):
        return all(reduce(entry) == 0 for entry in vector)

    vec = lambda *coords: sp.Matrix(coords)
    B, D, U = vec(1, 0, 0), vec(0, 1, 0), vec(x, y, s)
    reflect = lambda axis, v: 2*axis.dot(v)*axis - v
    C, V = reflect(B, U), reflect(D, U)
    W = reflect(V, D)
    K, J = vec(y, x, 0), vec(0, 2*y*s, 2*T - 1)
    assert reduce(U.dot(U) - 1) == 0
    assert zero(C.cross(V) - 2*s*K) and zero(B.cross(W) - J)
    assert reduce(C.dot(V) - (half - 2*T)) == 0
    assert reduce(B.dot(W) + 2*x*y) == 0
    assert reduce(J.dot(K) - y*s) == 0 and reduce(J.dot(V) - s) == 0
    assert reduce(J.dot(J) - (1 - T)) == 0
    assert reduce(4*x**2 - K.dot(K) - s**2) == 0
    assert reduce(4*s**2 - J.dot(J) - (2 - 3*T)) == 0
    assert [P(value) for value in (0, 3*half**2, half**2, half)] == [1, 1, -1, -1]


def characteristic_two():
    delta = sp.Symbol('delta')
    mod = sp.Poly(delta**2 + delta + 1, delta, modulus=2)
    def reduce(entry):
        return sp.rem(sp.Poly(entry, delta, modulus=2), mod).as_expr()
    def matrix(m):
        return m.applyfunc(reduce)
    B, D, U = (sp.Matrix(values) for values in
               ([[1, 1], [0, 1]], [[1, delta], [0, 1]], [[0, 1], [1, 0]]))
    t = matrix(D*U)
    C, V, W = matrix(B*U*B), matrix(D*U*D), matrix(t*D*t.adjugate())
    K, J = matrix(C*V), matrix(B*W)
    assert matrix(K) == sp.Matrix([[delta,delta],[delta+1,0]])
    assert matrix(J) == sp.Matrix([[0,delta+1],[delta,delta]])
    assert [reduce(m.trace()) for m in (K, J, J*K.adjugate(), K*D, J*V)] == (
        [delta, delta, delta, delta + 1, delta + 1])
    assert all(reduce(m.det()) == 1 for m in (B, D, U, t, C, V, W, K, J))


if __name__ == '__main__':
    check_words(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None)
    odd_characteristic()
    characteristic_two()
    print('R13, R14, odd-characteristic identities, characteristic-two traces: OK')
