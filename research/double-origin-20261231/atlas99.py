"""Check the ruled surface intersection table in total transform coordinates."""
from sympy import Matrix, SparseMatrix, diag, eye, zeros, symbols, expand, diff

def check(m):
    n = 2*m+4
    G = diag(Matrix([[-m, 1], [1, 0]]), -eye(n-2))
    H, f, *es = eye(n).columnspace()
    plus, minus = es[:m], es[m:2*m]
    e, D = es[-2:]
    B0, Bi, E = f-plus[0]-minus[0], f-e-D, e-D
    arms = [a[j]-a[j+1] for a in (plus, minus) for j in range(m-1)]
    C = Matrix.hstack(E, Bi, H, B0, *arms)
    M = -C.T*G*C
    det = M.det(method="domain-ge")
    assert det == 4*m*(m-1)
    assert M[1:,1:].det(method="domain-ge") == 2*m*(m-1)
    eps = C.T*G*D
    assert list(eps) == [1,1]+[0]*(2*m)
    v = Matrix([m-1, m, 2, m]+list(range(m-1,0,-1))*2)
    w = Matrix([1, 2, 2, m]+list(range(m-1,0,-1))*2)
    assert M*v == (2*m-2)*eps
    assert M*w == Matrix([t-2 for t in M.diagonal()])+2*eps
    K = -2*H-(m+2)*f+sum(es, zeros(n,1))
    assert K == -2*D-C*w
    A = 2*H+2*m*f-sum(es,zeros(n,1))
    assert A == (2*m-2)*D+C*v
    assert (A.T*G*A)[0] == 2*m-2 and (A.T*G*D)[0] == 1
    q = sum(plus,zeros(n,1))-sum(minus,zeros(n,1))
    assert (q.T*G*q)[0] == -2*m and (q.T*G*A)[0] == 0
    assert Matrix.hstack(C,D).T*G*q == zeros(n-1,1)
    assert Matrix.hstack(C,D,q).det(method="domain-ge") in (2*m,-2*m)
    return det, (A.T*G*A)[0], (q.T*G*q)[0]

for m in range(2,37):
    d,r,q = check(m)
    if m in (2,3,4,10,20,36):
        print(f"m={m} det={d} r={r} q^2={q}")
print("35 total transform lattices checked")

z, Z, u = symbols("z Z u")
for m in range(2,66,2):
    s = sum(Z**i for i in range(0,m,2))
    zp, Zp, up = z*Z, 1-2*Z**m, 4*u*s
    assert expand(1-Zp**2-zp**m*up-4*Z**m*s*(1-Z**2-z**m*u)) == 0
    jac = diff(Zp,Z)*diff(zp,z)-diff(Zp,z)*diff(zp,Z)
    assert expand(jac*z**m+2*m*zp**m) == 0
    for t in (zp,Zp,up):
        assert expand(t.subs({z:-z,Z:-Z})-t) == 0
print("32 even degrees: involution, surface relation and volume checked")
