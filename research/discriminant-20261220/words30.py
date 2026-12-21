"""G623, G629 and G630. Construct J over Z and cross-check by differentiation."""
from flint import fmpz_mpoly_ctx
from hashlib import sha256

A = fmpz_mpoly_ctx.get(("W", "Q"))
W, Q = A.gens()
one = W**0

def quo(f, g):
    assert g
    r = f // g
    assert g * r == f
    return r

def poly(coefs, x):
    v = 0*x
    for c in reversed(coefs):
        v = x*v+c
    return v

def D(roots, t):
    v = one
    for c in roots:
        v *= t-c
    return v

def change(b, roots, kind, coeff):
    if kind == "S":
        assert coeff[0] == 0
        v = coeff[1]
        for c in roots:
            v *= -c
        return b-v, roots
    if kind == "W":
        return b, tuple(c-b*coeff[0] for c in roots)
    assert kind == "X" and len(roots) == 1 and coeff == ()
    return -roots[0], (-b,)

def det(g, h):
    return g.derivative(0)*h.derivative(1)-g.derivative(1)*h.derivative(0)

def check_chart(b, roots, w, n, f, s):
    assert w*f == n*(n-b) and w*s == n*D(roots, f)
    assert (n-b)*s == f*D(roots, f)

def jump(b, roots, state, kind, coeff):
    w, n, f, s = state
    v, new = change(b, roots, kind, coeff)
    if kind == "S":
        f = f + poly(coeff, s)
        n = quo(f*D(new, f), s)+v
        w = quo(n*D(new, f), s)
    elif kind == "W":
        r = poly(coeff, w)
        f = f - 2*n*r + w*r*r + b*r
        n = n-w*r
        s = quo(n*D(new, f), w)
    else:
        w, n, f, s = s, f-roots[0], n-b, w
    check_chart(v, new, w, n, f, s)
    return v, new, (w, n, f, s)

def determinant(roots, moves, verbose=False):
    assert roots and all(roots)
    b = 0
    data = [(b, roots)]
    for op, coeff in moves:
        b, roots = change(b, roots, op, coeff)
        assert b or all(roots)
        data.append((b, roots))
    f = W*Q**2-b*Q
    state = W, W*Q, f, Q*D(roots, f)
    check_chart(b, roots, *state)
    num = den = one
    for i in range(len(moves)-1, -1, -1):
        op, coeff = moves[i]
        inv = tuple(-c for c in coeff)
        old = state
        b, roots, state = jump(b, roots, state, op, inv)
        assert data[i] == (b, roots)
        if op == "S":
            num *= D(roots, state[2])
            den *= D(roots, old[2])
        elif op == "X":
            num *= -state[0]
            den *= state[1]
        if verbose:
            print("  undo", op, "Q-degrees W,N,f,S =", [int(x.degrees()[1]) for x in state])
    y, xy, z, s = state
    j = quo(num, den)
    assert j and det(y, xy) == j*y
    assert det(s, z)*D(roots, z) == -j*s**2
    assert (det(z, y) == -2*xy*j)
    for op, coeff in moves:
        b, roots, state = jump(b, roots, state, op, coeff)
    assert state == (W, W*Q, f, Q*D(roots, f))
    return b, roots, j, y, s

def digest(j):
    terms = sorted((int(i), int(k), int(v)) for (i,k),v in j.to_dict().items())
    return len(terms), sha256(str(terms).encode("ascii")).hexdigest()

def example(roots, moves, expected=None):
    print("initial roots", roots, "moves", moves)
    b, d, j, y, s = determinant(roots, moves, True)
    print("last b,roots", b, d, "J degrees", j.degrees(), "terms and digest", *digest(j))
    n = int(j.degrees()[1])
    lead = [(int(i),int(v)) for (i,k),v in j.to_dict().items() if k == n]
    if expected is not None:
        m, C, r = expected
        a = (m-1)//2
        assert len(roots) == a and n == m*r+1
        assert len(lead) == 1 and lead[0][0] == a*r
        assert s.degrees()[1] == m*C
        assert y.degrees()[1] == m*(m*r+1)//a
        print("matched m,C,r", expected, "leading coefficient", lead)
    return j

if __name__ == "__main__":
    S = lambda *v: ("S",(0,)+v)
    B = lambda *v: ("W",v)
    swap = ("X",())
    j = example((1,), [S(1,1)], (3,1,1))
    assert j == 1-Q*(1+Q*(W*Q**2-Q-1))
    example((1,), [S(0,1),B(0,1),swap], (3,4,5))
    example((1,), [S(1,1),B(1,1),swap], (3,4,5))
    example((1,2), [S(1), B(-1), S(1)], (5,6,7))
    example((1,1), [S(1), B(1), S(1)], (5,6,7))
    example((1,-2,1), [S(-2)], (7,1,2))
    example((2,), [swap,swap,B(2),B(-2),S(1),S(-1)])
    print("All round trips, chart relations and three differentiated determinants agree.")
