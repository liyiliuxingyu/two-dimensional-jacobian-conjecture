"""Finite checks for the half-support cover. No assertion beyond the given ranges."""
from itertools import permutations, product
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")


def normalized(k, p, r, l, q, h):
    # Each of the four classes is labelled by 0,...,k-1.
    # Use x, Ax, Bx, ABx for labels. The other five bijections are free.
    A = (tuple(range(k, 2*k)) + p + tuple(range(3*k, 4*k))
         + tuple(2*k+j for j in r))
    B = (tuple(range(2*k, 3*k)) + tuple(3*k+j for j in l)
         + q + tuple(k+j for j in h))
    return A, B


def local(k, A, B):
    return (all(A[B[A[x]]] == B[x] for x in range(2*k)) and
            all(B[A[B[x]]] == A[x] for i in (0, 2*k) for x in range(i, i+k)))


def orbit(A, B):
    seen, now = {0}, [0]
    for i in now:
        for j in (A[i], B[i]):
            if j not in seen:
                seen.add(j)
                now.append(j)
    return len(now)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def cycle_type(A):
    result, todo = [], set(range(len(A)))
    while todo:
        x = min(todo)
        size = 0
        while x in todo:
            todo.remove(x)
            size += 1
            x = A[x]
        result.append(size)
    return tuple(sorted(result))


def rotations(k, A, B):
    I = tuple(range(4*k))
    mu = tuple(A[i] if i < 2*k else i for i in I)
    nu = tuple(B[i] if i//k in (0, 2) else i for i in I)
    ai, bi = inverse(A), inverse(B)
    mu2 = tuple(B[mu[bi[i]]] for i in I)
    nu2 = tuple(A[nu[ai[i]]] for i in I)
    for one, two, ring in ((mu, mu2, A), (nu, nu2, B)):
        assert cycle_type(one) == (1,)*(2*k)+(2*k,)
        assert cycle_type(two) == cycle_type(one)
        assert all((one[i] == i) != (two[i] == i) for i in I)
        inv = inverse(two)
        assert tuple(one[inv[i]] for i in I) == ring
    # This test uses chosen restrictions, not a claim about orientation of a global lift.


for k in range(1, 4):
    P = tuple(permutations(range(k)))
    accepted = transitive = 0
    for p, r, l, q, h in product(P, repeat=5):
        A, B = normalized(k, p, r, l, q, h)
        if not local(k, A, B):
            continue
        accepted += 1
        assert r == q == inverse(p) and l == p and h == P[0]
        full = orbit(A, B) == 4*k
        assert full == (cycle_type(p) == (k,))
        transitive += int(full)
    assert (accepted, transitive) == (factorial(k), factorial(k-1))
    print("grid", k, "tested", len(P)**5, "local", accepted, "transitive", transitive)

for k in range(1, 65):
    p = tuple((x+1) % k for x in range(k))
    q = inverse(p)
    A, B = normalized(k, p, q, p, q, tuple(range(k)))
    assert orbit(A, B) == 4*k and local(k, A, B)
    assert cycle_type(A) == cycle_type(B) == (2*k, 2*k)
    rotations(k, A, B)
print("cyclic models 1..64 checked including support transport")
