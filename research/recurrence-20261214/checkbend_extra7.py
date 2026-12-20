"""B6-15. Independent first-order Horner bounds on all nine arcs.
Run from the repository root with assertions enabled, using python -B.
"""
from math import comb
from checkbend7 import (C, S, jets, Fr, point, disk, small, ZERO, ONE, conjugate,
                        route, subdivide, val, I, deriv, embedding, new_pair,
                        even_curve)
from seven5 import real_representative

if not __debug__:
    raise RuntimeError("Enable assertions")


def velocity(p, q, h):
    return -val([val(deriv(row),q) for row in p], h)/val(
        deriv([val(row,q) for row in p]), h)


def verify(lines, start, target, c):
    # Independent isolation by contraction q -> q - (x(q)-y(q))/k.
    p, r = lines[start], lines[target]
    d = C(c.x, c.y, S//10**11)
    assert d.hi*10 < 9*S
    x, y = small(p, c), small(r, c)
    k = velocity(p,c,x) - velocity(r,c,y)
    v = velocity(p,d,small(p,d)) - velocity(r,d,small(r,d))
    assert (1-v/k).hi*2 < S and ((x-y)/k).hi*2*10**11 < S

    def segment(t, last):
        # Direct complex interval substitution, no second-order Horner bound.
        q = d*t
        roots = {name: small(poly,q) for name,poly in lines.items()}
        a, b = roots[start], roots[target]
        if last:
            assert (d*(velocity(r,q,b)-velocity(p,q,a))).pos()
        else:
            assert (a-b).lo > 0
        for name,z in roots.items():
            if name in (start, target):
                continue
            area = (z-b)*(a-b).conj()
            assert (abs(area.y)>area.e or ((z-a)*(z-b).conj()).pos()), (name,q)

    cut = Fr(99,100)
    front = subdivide(lambda t: segment(t, False), ZERO, cut)
    tail = subdivide(lambda t: segment(t, True), cut, ONE)
    print(start, "to", target, "direct intervals:", front, tail, flush=True)


def run():
    even = jets.companions.even
    f = even_curve(*embedding(even))
    g = route(even_curve(*new_pair(even)), I)
    lines = {"B": even_curve(disk(0),disk(1),disk(0)), "SG":g,
             "SbarG":conjugate(g), "F":f, "barF":conjugate(f),
             "E":jets.normalized(real_representative())}
    h = {k:small(p,disk(0)) for k,p in lines.items()}
    assert (h["E"]-h["F"]).pos() and 1000*h["E"].hi < 8*S
    assert h["F"].x-h["F"].e > 6*S//1000 and 1000*h["F"].hi < 8*S
    assert h["F"].y+h["F"].e < -S//1000
    assert h["SG"].pos() and h["SG"].y < -h["SG"].e and h["SG"].hi*1000 < S
    for k in ("F","E"):
        a,b,c = (h[name]-h[k] for name in ("B","SG","SbarG"))
        for v in (a*b.conj(),b*c.conj(),c*a.conj()):
            assert abs(v.y)>v.e
    print("Three exterior points and their directions to the inner disk verified.")
    verify(lines, "F", "B", point(".7961278725745032", "-.2975407637537607"))
    verify(lines, "F", "SG", point(".7944578652809265", "-.285220537109819"))
    verify(lines, "F", "SbarG", point(".7744236717505412", "-.3000629371606767"))
    verify(lines, "E", "B", point(".8922378176153974", "0"))
    verify(lines, "E", "SG", point(".8780844693413304", ".016805982509015948"))
    assert comb(7,5)*2**5 == 672
    print("Five arcs, nine after reflection, 672 cases.")


if __name__ == "__main__":
    run()
