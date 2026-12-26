"""Second coefficients at theta = -1, from the ODE and cyclic convolution."""
from math import gcd
from flint import nmod_poly
from sympy import isprime, n_order

if not __debug__:
    raise RuntimeError("Enable assertions")


def implicit(D, p, z, subset, s):
    x = nmod_poly([0,1],p)
    F = [x**0]
    for a in sorted(subset):
        F[0] *= 1-pow(z,a,p)*x
    G = [(1-x**D)//F[0]]
    assert F[0]*G[0] == 1-x**D
    one, _, inv = F[0].xgcd(G[0])
    assert one == 1
    for j in (1,2):
        rhs = sum(F[a].derivative()*G[j-1-a] for a in range(j))
        if j == 1:
            rhs += len(subset)*x**(D-1)
        assert rhs.degree() < D-1
        Z = rhs.integral() - sum(F[a]*G[j-a] for a in range(1,j))
        U = x*(((Z//x)*inv) % F[0])
        V, rem = divmod(Z-U*G[0], F[0])
        assert rem == 0 and V[0] == 0 and U.degree() <= len(subset)
        assert V.degree() <= D-len(subset)
        F.append(U)
        G.append(V)
        assert sum(F[a]*G[j-a] for a in range(j+1)).derivative() == rhs
    # Coefficients of -x F'(x)/F(x) by formal division in epsilon and x.
    out = [[0]*(s+1) for _ in F]
    for a in range(3):
        for n in range(1,s+1):
            out[a][n] = (-n*int(F[a][n]) -
                         sum(int(F[b][i])*out[a-b][n-i]
                             for b in range(a+1) for i in range(1,n))) % p
    return [row[1:] for row in out]


def cyclic(D, p, z, subset, s):
    S = [sum(pow(z,a*n,p) for a in subset) % p for n in range(D)]
    nonzero = [r for r in range(1,D) if S[r]]
    B = {r: S[r]*pow(r,-1,p) % p for r in nonzero}
    R, T = [], []
    for n in range(1,s+1):
        b = sum(B[r]*S[(n-r) % D] for r in nonzero)
        c = sum(B[r]*B[t]*S[(n-r-t) % D]*(n+r+t+D*(r+t>D))
                for r in nonzero for t in nonzero)
        R.append(n*pow(D,-1,p)*b % p)
        T.append(n*pow(2*D*D,-1,p)*(2*(2*len(subset)-D)*b+c) % p)
    return [S[1:s+1], R, T]


def compare(D, p, z, subset, s):
    assert isprime(p) and p>D and n_order(z,p)==D
    a = implicit(D,p,z,subset,s)
    b = cyclic(D,p,z,subset,s)
    assert a == b
    return a


for d,h,u in ((27,109,97),(35,71,49)):
    for E in ({0},{0,1,3,7},set(range(5,d))):
        compare(d,h,u,E,d-1)
    print("D",d,"three sizes, all indices 1..D-1 agree")

D,p,z,s = 1001,2003,25,6
print("D, prime, image of primitive root, s:",D,p,z,s)


def coset(a,k):
    return set(range(a,D,D//k))


C = coset(2,7) | coset(3,11)
pair = [C | coset(i,77) for i in (0,1)]
assert all(len(E)==95 for E in pair) and gcd(95,D)==1 and pair[0]!=pair[1]
a,b = (compare(D,p,z,E,s) for E in pair)
assert a[0]==b[0]==[0]*s and a[1]==b[1]
print("common first variation mod p",a[1])
delta = [(u-v) % p for u,v in zip(a[2],b[2])]
assert delta[0]
print("quadratic coefficient differences mod p",delta)
