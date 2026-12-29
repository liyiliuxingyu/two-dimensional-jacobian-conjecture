"""A65. Exact coefficient recursion over F_p, with D monic, reduced b_l=0.
The polynomial ring is stored as sparse monomials with 7 bits per exponent.
"""
from collections import defaultdict
from math import isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def weight(x, weights):
    total = 0
    for w in weights:
        total += (x % 128) * w
        x //= 128
    assert x == 0
    return total


def equations(l, s):
    p, N = 4*l-3, 2*l
    assert 3 <= l and 2 <= s < l and 4*l < 128
    assert all(p%i for i in range(2, isqrt(p)+1))
    weights = tuple(range(l-s, l-1)) + (l, N-1)
    one = {0: 1}

    def combine(terms):
        g = defaultdict(int)
        for t, u, v in terms:
            r = t % p
            if not r or not u or not v:
                continue
            for i, a in u.items():
                for k, b in v.items():
                    g[i+k] += r*a*b
        return {i:a%p for i,a in g.items() if a%p}

    def lin(*pairs):
        return combine((t,u,one) for t,u in pairs)

    def mul(u,v):
        return combine([(1,u,v)])

    def convolution(u,v):
        return [combine((1,u[i],v[k-i])
                        for i in range(max(0,k-len(v)+1),min(k+1,len(u))))
                for k in range(len(u)+len(v)-1)]

    def div(t):
        return pow(t,-1,p)

    h,e = {128**(s-1):1}, {128**s:1}
    b = [{} for _ in range(l+1)]
    b[0] = lin((-1,h))
    for i in range(2,s+1):
        b[i] = {128**(s-i):1}
    bb = convolution(b,b)
    B = bb[:]
    for i in range(l+1):
        B[i] = combine([(1,B[i],one),(1,h,b[i])])
    B[1] = lin((-2*div(3),e))
    R = bb[:]
    for i in range(l+1):
        R[i] = combine([(1,R[i],one),(2,h,b[i])])
    R[1] = lin((-4,e))
    L = convolution(R,bb)
    A = [{} for _ in range(N+1)]
    D = [{} for _ in range(N)] + [one]
    for i in range(N-1,-1,-1):
        known = combine((1,A[k],D[N+i-k]) for k in range(i+1,N))
        A[i] = lin((1,L[N+i]),(-1,known))
        D[i] = lin((3*div(2*i-3),A[i]),(-6*div(2*i-3),B[i]))
        assert all(weight(x,weights)==N-i for x in A[i].keys()|D[i].keys())
    c = lin((-div(12),mul(h,D[2])))
    lam = lin((div(12),mul(e,D[2])))
    for i in range(l+1):
        L[i+2] = combine([(1,L[i+2],one),(8,c,b[i])])
    L[3] = lin((1,L[3]),(-16,lam))
    eqs = {N-1:A[1], N:lin((1,A[0]),(-1,mul(h,h)))}
    A[1],D[1],A[0],D[0] = {},lin((-4,e)),mul(h,h),lin((-1,mul(h,h)))
    AD = convolution(A,D)
    for k in range(N-1,-1,-1):
        diff = lin((1,L[k]),(-1,AD[k]))
        if k < 4:
            assert not diff
        else:
            eqs[2*N-k] = diff
    for t,f in eqs.items():
        assert all(weight(x,weights)==t for x in f)
        assert all(x//(128**s)<=1 for x in f)
    return p, weights, eqs


if __name__ == "__main__":
    for s in range(6,10):
        p,w,E=equations(10,s)
        print(s,w,[(i,len(e)) for i,e in E.items()],sum(map(len,E.values())))
