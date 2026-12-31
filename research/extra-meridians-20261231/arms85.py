"""Symbolic matching determinants for the two trees and path recurrences."""
from sympy import Matrix, cancel, eye, factor, expand, symbols
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions")

t = symbols("t")


@lru_cache(maxsize=None)
def path(n):
    if n < 2:
        return (1, 1-t)[n]
    return expand((1-t)*path(n-1)+t*path(n-2))


def torus(n, m):
    return cancel((1-t)*(1-t**(n*m))/((1-t**n)*(1-t**m)))


def checks(arms, n, m):
    size = 1+sum(arms)
    assert size == (n-1)*(m-1)
    a,b = [0], []
    edges = set()
    v = 0
    for length in arms:
        u = 0
        for i in range(length):
            v += 1
            edges.update({(u,v),(v,u)})
            (b if i%2 == 0 else a).append(v)
            u = v
    N = Matrix([[int((i,j) in edges) for j in b] for i in a])
    assert abs(N.det()) == 1
    k = len(a)
    u,v = eye(size),eye(size)
    u[:k,k:] = N
    v[k:,:k] = -N.T
    D = expand((eye(size)-t*u*v).det(method="berkowitz"))
    assert expand(((1-t)**2*eye(k)+t*N*N.T).det()-D) == 0
    assert expand(D-torus(n,m)) == 0
    assert (u*v)**(n*m) == eye(size)
    print("arms", arms, "torus", n, m, "det", factor(D))


checks((1,2,2), 3, 4)
checks((1,2,4), 3, 5)
for n in range(2,81,2):
    assert expand(path(n)-sum((-t)**j for j in range(n+1))) == 0
    assert expand(path(n)-torus(2,n+1)) == 0
print("path determinants for even orders 2..80 matched")
