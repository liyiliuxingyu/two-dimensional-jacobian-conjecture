"""List necessary leading exponents from the contact bounds; not a lifting test."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import accumulate
from math import floor
import sympy as sy


@lru_cache(None)
def tails(n, count, bottom=1):
    if count == 0:
        return frozenset([()])
    out = set()
    for size in range(bottom, count+1):
        for k in range(-n+1, n):
            extra = (Q(k, size),)*size
            for rest in tails(n, count-size, size):
                out.add(tuple(sorted(extra+rest)))
    return frozenset(out)


def profiles(n):
    out = set()
    for h in range(2,n+1):
        for v in range(-h+1,h):
            a = Q(v,h)
            if a.denominator != h:
                continue
            for t in range(1,n//h+1):
                if (n-t)*a >= t:
                    continue
                for rest in tails(n,n-h*t):
                    if sum(rest)+t*v < 0:
                        continue
                    cost = t*(h-1)*a + sum(max(a,u) for u in rest)
                    if cost >= t:
                        continue
                    roots = tuple(sorted(rest+(a,)*(h*t), reverse=True))
                    mass = sum(u for u in roots if u>0)
                    assert 0<mass<n and mass.denominator==1
                    bounds = tuple(map(floor,accumulate(roots)))
                    out.add((a,t,roots,bounds))
    return sorted(out)


if __name__ == "__main__":
    for degree in (2,3,4,5):
        rows = profiles(degree)
        print("degree",degree,"profiles",len(rows))
        for a,t,roots,bounds in rows:
            print(str(a),t," ".join(map(str,roots)),"bounds",*bounds)
    rows = profiles(4)
    assert {(a,t) for a,t,_,_ in rows} == {
        (Q(1,4),1),(Q(1,2),2),(Q(-1,2),1),(Q(-1,3),1),(Q(-2,3),1)}
    assert len(rows)==6
    x,b,A,B,D,g = sy.symbols("x b A B D g")
    f = A*b**3*x**2 + b**2*(B*b+D)*x+g
    y = 2*A*b*x+B*b+D
    H = b*(B*b+D)**2-4*A*g
    assert sy.expand(b*4*A*f - (b*y)**2 + b*H)==0
    z = sy.Symbol("z")
    assert sy.cancel((b*y).subs(x,(z/b-B*b-D)/(2*A*b))-z)==0
    print("Quadratic change and inverse on b nonzero checked")
