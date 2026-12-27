"""G2054-2068. Symbolic checks and integer tables for G317's systems.
No entry here asserts the existence of a solution of (317).
"""
from itertools import product
from math import gcd
from sympy import symbols, cancel, expand, diff, Function


def equal(A, B):
    assert cancel(A-B) == 0, expand(A-B)


def check_forms():
    N, d, r, u, v, A, s, beta = symbols("N d r u v A s beta")
    w, z, E, t = symbols("w z E t")
    m, h = N-d, (N-d)*r+1
    P, P2 = A+u, E+w
    V, V2 = P-r*s*v, P2-r*t*z
    B, B2 = N*u+s*h*v, N*w+t*h*z
    cross = P*B2+P2*B-m*P*P2-N*u*w-r*h*s*t*v*z
    Q = ((N*r+1)*P*P2-N*r*A*E-h*V*V2)/r
    equal(cross, Q)
    eq = {w:u, z:v, E:A, t:s}
    Q0 = Q.subs(eq)
    delta2 = N*u*(u-1)+v*((s*r-1)*(s*h-1)+(s-1)*beta)+s*s*r*h*v*(v-1)
    left = 2*P*B-m*P**2+(m-2)*P-2*B-delta2
    equal(left, Q0-P+(m-1)*V-N*u-(s+1)*v-(s-1)*beta*v)
    W = Q0-A+(m-1)*V-(s-1)*(u+(beta+1)*v)
    for b in (N, 1):
        equal((left+(N/s+1)*u+2*v-W).subs(s, b), 0)
    equal((left+2).subs({s:N,v:0}),
          (u-1)*(d*u-2)+2*A*(d*u-1)-m*A*(A-1))
    equal(N*u+s*v-m*V, B-m*P)
    equal(Q.subs({w:1,E:0,z:0}), d*V+s*(N*r+1)*v)
    print("ruled surface, far corrections, conductor and polar identities: OK")


def local_coordinates():
    y = symbols("y")
    # Z=1/x, T=y^r, s=y*k^(1/r). Replace k^(1/r) by K.
    K, H, T = symbols("K H T")
    phi = Function("phi")
    f = K/(1+y*K*phi(T))
    equal(diff(f, K)*(1+y*K*phi(T))**2, 1)
    equal(f-H/(1+y*H*phi(T)),
          (K-H)/((1+y*K*phi(T))*(1+y*H*phi(T))))
    # Germ y=tau^s, k^(1/r)=1+y^2+tau^beta in formal coordinates.
    # Compare the actual terms before division by a unit for all conjugates.
    count = 0
    for N in range(4, 12):
        for r, p, q in product(range(1, 7), (4, 7, 13), (5, 9, 11)):
            if gcd(p, q) != 1:
                continue
            beta = N*(p+q-1)+1
            h = (N-1)*r+1
            for s in (1, N):
                slopes = (s*h, s*(h+2), s*h+beta)
                differences = [next(b for b in slopes if j*b % (s*r))
                               for j in range(1, s*r)]
                assert sum(differences)-s*r+1 == \
                    (s*r-1)*(s*h-1)+(s-1)*beta
                if s == N:
                    # Intersection with k^(1/r)=1+y^2 at fixed T.
                    cross = sum(N*h+(0 if j*h % r else beta) for j in range(r))
                    assert cross == N*r*h+beta
                count += 1
    print("conjugate orders on model far branches", count)


def data(n, d, i, r):
    N, m, j, e = d*(n+1)+2, d*n+2, n+1-i, n+1
    a, b = m*i, m*j-1
    p, q = a*r+i, b*r+j
    if gcd(p, q) != 1:
        return 0
    M, K, h = a*q, a+b, m*r+1
    assert K == N*n+1 and a*q-b*p == i and h*i == p
    beta = N*(p+q-1)+1
    U = (p-1)*(q-1)
    S = N*U-1
    SB = N*S-(N-2)
    assert SB == (N*p-N)*N*q+(N-1)*(N-1-N*p)-(N*p-1)
    assert S == (p-1)*N*q+N-1-N*p
    far = M-K
    E0 = n, far, U, i*q
    B0 = n*(N-1), far, S, N*i*q-e

    def cross(C, H):
        u, v, A, V = C
        U1, V1, A1, W1 = H
        a1 = (N*r+1)*(u+A)*(U1+A1)-N*r*A*A1-h*V*W1
        assert a1 % r == 0
        return a1//r

    for s, H0 in [(1, E0), (N, B0)]:
        u, v, A, V = H0
        assert A+u == V+s*r*v
        assert N*u+s*v-m*V == (-1 if s == 1 else -e*d)
        assert d*V+s*(N*r+1)*v == (S if s == 1 else SB)
        assert N//s*u+v == M-(1 if s == 1 else e)
        # Formal rows test the identities, not individual feasibility.
        for x, y, a0 in ((u, v, A), (1, 0, 0), (0, 1, s*r+2), (2, 3, 3*s*r)):
            c = a0+x-s*r*y
            D = d*c+s*(N*r+1)*y
            C = x, y, a0, c
            L = N//s*x+y
            W = cross(C, C)-a0+(m-1)*c-(s-1)*(x+(beta+1)*y)
            assert cross(C, E0)+a0 == x*S+s*p*q*y
            assert cross(C, B0)+e*D == N*(cross(C, E0)+a0)
            if s == 1:
                assert cross(C, B0)+e*D-beta*y == L*S
                assert n*D+L*U-a0-cross(C, E0)+cross(C, C) == W
            else:
                assert cross(C, E0)+a0-beta*y == L*S
                assert n*D+L*SB-e*D-cross(C, B0)+cross(C, C) == W
            assert (W-L-x-y) % 2 == 0

    if N <= 6 and r == (2 if (N, n, i) == (5, 2, 2) else 1):
        print("N,n,i,j,a,b,r,p,q,M,far,beta", N,n,i,j,a,b,r,p,q,M,far,beta)
    return 1


if __name__ == "__main__":
    check_forms()
    local_coordinates()
    counts = [data(n, d, i, r) for n in range(1, 19)
              for d in range(1, 7) for i in range(1, n+1) for r in range(1, 16)]
    print("coprime numerical systems", sum(counts), "of", len(counts))
