"""G350-352. Enumerate Laurent translations for one coordinate (rational data).
The examples are synthetic. This does not assert that a Keller mate exists.
"""
from itertools import product
from pathlib import Path
import sys
import sympy as sp

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "contact-20261220"))
from symmetry20 import centered_order


def terms(expr, t, y):
    """Dictionary indexed by pairs of integers for Laurent polynomials."""
    expr = sp.expand(expr)
    data = {}
    for term in sp.Add.make_args(expr):
        a, b = (sp.sympify(term.as_powers_dict()[z]) for z in (t, y))
        coeff = sp.cancel(term / (t**a * y**b))
        if not (a.is_Integer and b.is_Integer and b >= 0 and coeff.is_Rational):
            raise ValueError("Expected a rational Laurent polynomial")
        if coeff:
            data[int(a), int(b)] = coeff
    return data


def shifts(F, x, y, b):
    """Return (principal part in x-b, residual degree) for all integral shifts.
    Raise on any unresolved non-rational leading root. Never drop such roots.
    """
    t = sp.Dummy("t")
    rows = []

    def descend(expr, part, cap):
        data = terms(expr, t, y)
        if not data:
            return
        if min(a for a, j in data) >= 0:
            degree = max((j for a, j in data if not a), default=0)
            if degree > 0:
                rows.append((sp.cancel(part.subs(t, x - b)), degree))
        slopes = set()
        for a, j in data:
            for c, k in data:
                if j > k and a > c and (a - c) % (j - k) == 0:
                    h = (a - c) // (j - k)
                    if h < cap:
                        slopes.add(h)
        for h in sorted(slopes, reverse=True):
            val = min(a - h*j for a, j in data)
            if val >= 0:
                continue
            face = sp.Poly(sum(v*y**j for (a, j), v in data.items()
                               if a - h*j == val), y, domain=sp.QQ)
            roots = face.ground_roots()
            if sum(roots.values()) != face.degree():
                raise ValueError("A face needs an algebraic coefficient field")
            for root in sorted(roots):
                if root:
                    piece = root*t**(-h)
                    descend(expr.subs(y, y+piece), part+piece, h)

    descend(F.subs(x, b + t), sp.Integer(0), sp.oo)
    assert len({h for h, _ in rows}) == len(rows)
    return rows


def exact_polynomial(expr, x, y):
    return sp.Poly(sp.cancel(expr), x, y, domain=sp.QQ).as_expr()


def main():
    x, y = sp.symbols("x y")
    J = 1/(x-1)**2 + 1/(x+1)**2
    base = x**2*(x**2-1)**2
    F = exact_polynomial(base*(y-2/x**2)*(y+2*J), x, y)
    candidates = [shifts(F, x, y, c) for c in (-1, 0, 1)]
    assert candidates == [
        [(0, 1), (sp.cancel(-2/(x+1)**2), 1)],
        [(0, 1), (2/x**2, 1)],
        [(0, 1), (sp.cancel(-2/(x-1)**2), 1)]]
    assert shifts(F, x, y, 7) == [(0, 2)]
    count = {1: 0, 2: 0}
    for triple in product((0, 1), repeat=3):
        R = sum(opts[select][0] for opts, select in zip(candidates, triple))
        G = exact_polynomial(F.subs(y, y+R), x, y)
        assert sp.Poly(G, y).LC() == sp.Poly(F, y).LC()
        assert sp.Poly(G, x).LC() == sp.Poly(F, x).LC()
        order, c, H = centered_order(G, x, y)
        assert (order, c) == (2, 0)
        move = sp.cancel(H.subs(x, -x)+H)
        assert sp.cancel(G.subs({x: -x, y: -y+move}, simultaneous=True)-G) == 0
        poles = [b for b in (-1, 0, 1) if sp.denom(move).subs(x, b) == 0]
        group = 1 + int(triple[0] == triple[2])
        assert poles == ([0] if group == 1 else [-1, 0, 1])
        assert all(sp.residue(move, x, b) == 0 for b in poles)
        count[group] += 1
        print("choices", triple, "poles", poles, "orbit classes", group)
    assert count == {1: 4, 2: 4}
    tree = [i/x**7+j/x**4+k/x**2 for i, j, k in product((0, 1), repeat=3)]
    # Pairwise contact exponents for each leaf: 7 (four), 4 (two), 2 (one).
    F2 = exact_polynomial(x**38*sp.prod(y-h for h in tree), x, y)
    test = shifts(F2, x, y, 0)
    assert {h for h, _ in test} == {sp.cancel(h) for h in tree}
    assert all(degree == 1 for _, degree in test)
    F3 = sp.expand(F2**2+F2)
    test = shifts(F3, x, y, 0)
    assert len(test) == 8 and all(degree == 2 for _, degree in test)
    print("three levels, 8 leaves, residual degrees 1 and 2")
    assert shifts(x*y, x, y, 0) == []  # regular but constant residual
    assert shifts(x*y**2-y, x, y, 0) == [(0, 1), (1/x, 1)]
    # The last test has a nonzero residue. It cannot be a normalized Keller example.
    try:
        shifts(x**4*y**3-2*y, x, y, 0)
    except ValueError as exc:
        assert "algebraic" in str(exc)
        print("unresolved algebraic coefficients correctly rejected")
    else:
        raise AssertionError("Lost algebraic shifts")


if __name__ == "__main__":
    main()
