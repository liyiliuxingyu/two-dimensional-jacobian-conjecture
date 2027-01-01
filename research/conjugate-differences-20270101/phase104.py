"""Two direct exact checks: composition, versus first inverse residues."""
from fractions import Fraction as Q
from random import Random
from functools import lru_cache
from sympy import Poly, ZZ, QQ, symbols

y = symbols("y")
rng = Random(104)


def factors(f):
    # Solve the highest s-1 coefficients of f=T^d+... for monic T, T(0)=0.
    # Lower powers of T cannot affect those coefficients.
    n = f.degree()
    ans = []
    for s in range(2, n+1):
        if n % s:
            continue
        d = n // s
        T = Poly(y**s, y, domain=QQ)
        for k in range(1, s):
            a = (f.nth(n-k) - (T**d).nth(n-k))/d
            T += Poly(a*y**(s-k), y, domain=QQ)
        h = f.set_domain(QQ)
        while not h.is_zero and h.degree() % s == 0:
            h -= T**(h.degree()//s)*h.LC()
        if h.is_zero:
            ans.append(s)
    return ans


def residue(f, h):
    # For D=1+sum p_j Y^j and R=D^(h/n), n D R'=h D' R.
    n = f.degree()
    if h % n == 0:
        return Q(0)
    p = [(i, int(a)) for i, a in enumerate(f.all_coeffs()) if i and a]
    u = [Q(1)]
    for k in range(1, h+2):
        v = sum(((n+h)*i-n*k)*a*u[k-i] for i,a in p if i<=k)
        u.append(Q(v,n*k))
    return u[-1]


def examples(n):
    yield y**n + y
    yield y**n + 3*y**(n-1) - 1
    yield y**n + y**2 + 4
    for _ in range(3):
        yield y**n + sum(rng.randrange(-3,4)*y**i for i in range(n))
    for s in range(2,n):
        if n%s == 0:
            t = y**s - 2*y + 1
            yield t**(n//s) + t
            yield y**n + y**s


count = pairs = zeros = first = extra = 0
last = ()
for n in range(3,11):
    bound = 1+n*(n-1)*(n-3)//2
    for formula in examples(n):
        f = Poly(formula, y, domain=ZZ)
        count += 1
        ds = factors(f)
        get = lru_cache(None)(lambda h: residue(f,h))
        for r in range(2,n+1):
            if n%r:
                continue
            pairs += 1
            found = next((h for h in range(r,bound+1,r) if get(h)), None)
            assert (found is None) == any(r%s == 0 for s in ds)
            if found is None:
                zeros += 1
                extra += r not in ds
            elif found > first:
                first = found
                last = n, r, str(f.as_expr()), str(get(found))
print("Polynomials, divisor comparisons, vanishing, no exact factor",
      count, pairs, zeros, extra)
print("Largest first witness", first, last)
for r in range(4, 13):
    for s in range(2,r):
        if r%s == 0:
            ds = factors(Poly(y**(2*r)+y**s+1, y))
            assert s in ds and r not in ds
print("Composite controls through r=12 passed.")
print("All computations exact. These samples do not prove the finite bound.")
