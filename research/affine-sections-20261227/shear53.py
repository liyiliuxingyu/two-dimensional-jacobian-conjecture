"""Check the shear layer for N=4 and nonzero affine translation.
Work in a whole finite quotient algebra. No sampling of its roots.
"""
from math import comb,isqrt
from collections import Counter
from flint import nmod_poly
from sympy import nextprime
from sympy.ntheory.residue_ntheory import sqrt_mod


class BadPrime(Exception):
    pass


def ring_inv(a,R):
    g,s,_ = a.xgcd(R)
    if g.degree()!=0:
        raise BadPrime("non-unit")
    assert g.is_one()
    return s % R


def inverse_rows(A,B,p,q,t,ell):
    # Linear map on deg C <= 2, deg D <= 1. Append q C(0)-p D(0).
    mat = [[0]*5 for _ in range(5)]
    for i in range(3):
        for j in range(3):
            if i+j:
                mat[i+j-1][i] = (q*i-(p-t)*j)*B[j] % ell
    for j in range(2):
        for i in range(4):
            if i+j:
                mat[i+j-1][3+j] = ((q-t)*i-p*j)*A[i] % ell
    mat[4] = [q,0,0,-p % ell,0]
    mat = [row+[int(i==k) for k in range(5)] for i,row in enumerate(mat)]
    for i in range(5):
        k = next((k for k in range(i,5) if mat[k][i]),None)
        if k is None:
            raise BadPrime("rank")
        mat[i],mat[k] = mat[k],mat[i]
        s = pow(mat[i][i],-1,ell)
        mat[i] = [s*c%ell for c in mat[i]]
        for k in range(5):
            if k!=i:
                u = mat[k][i]
                mat[k] = [(a-u*b)%ell for a,b in zip(mat[k],mat[i])]
    return [row[5:] for row in mat]


def coefficients(r,u,ell):
    p,q = 3*r+1,2*r+1
    if ell<=p+q or u*u % ell != 3*(r+1)%ell:
        raise BadPrime("parameter")
    t = p*pow(q,-1,ell)%ell
    v = u*(u+1)*pow(2*(2*u*u-3),-1,ell)%ell
    A = [1,t,t*(2*v+t-1)*pow(2,-1,ell)%ell,
         t*(t-1)*(6*v+t-2)*pow(6,-1,ell)%ell]
    B = [1,1,v]
    if not A[-1] or not B[-1]:
        raise BadPrime("degree")
    return p,q,A,B


def run_one(r,u,ell,detail=False):
    p,q,A,B = coefficients(r,u,ell)
    Z = nmod_poly([],ell)
    one,x = nmod_poly([1],ell),nmod_poly([0,1],ell)
    a,b = nmod_poly(A,ell),nmod_poly(B,ell)
    ap,bp = a.derivative(),b.derivative()
    delta = ap*b*q-a*bp*p
    assert delta==x**4*(A[3]*B[2]%ell)
    R = (a**q-b**p).right_shift(5)
    assert R.degree()==6*r-2 and R*x**5==a**q-b**p
    if not R[0]:
        raise BadPrime("zero root")
    di = ring_inv(delta,R)
    c = a*a*ring_inv(b**3,R) % R
    assert (a*c.pow_mod(p,R))%R==one and (b*c.pow_mod(q,R))%R==one
    ct = one
    z,z2 = [x],[x*x]
    f = [None]
    ca,cb = [one],[one]
    for t in range(1,r+1):
        ct = ct*c%R
        # Known Jacobian terms, excluding the two leading-layer products.
        H = [Z,Z,Z,Z]
        for v in range(1,t):
            k = t-v
            F,G = f[k],f[v]
            for i,j in ((0,1),(1,0),(1,1),(2,0),(2,1)):
                H[i+j-1] = H[i+j-1]+F[i]*G[j+3]*((p-k)*j-(q-v)*i)
        H = [h%R for h in H]
        rows = inverse_rows(A,B,p,q,t,ell)
        base = [sum((H[k]*row[k] for k in range(4)),Z) for row in rows]
        free = [row[4] for row in rows]
        # Z=x+sum z_t w^-t. Only earlier terms contribute to zz and zzz.
        zz = sum((z[k]*z[t-k] for k in range(1,t)),Z)%R
        zzz = (x*zz+sum((z[k]*z2[t-k] for k in range(1,t)),Z))%R
        U,V = zz*A[2]+zzz*A[3],zz*B[2]
        for k in range(1,t):
            U += f[k][1]*z[t-k]+f[k][2]*z2[t-k]
            V += f[k][4]*z[t-k]
        for k in range(t):
            sign = (-1)**(t-k)
            U -= a*ca[k]*(sign*comb(p-k,t-k)%ell)
            V -= b*cb[k]*(sign*comb(q-k,t-k)%ell)
        U = (U+base[0]+x*base[1]+x*x*base[2]-a*ct*base[0])%R
        V = (V+base[3]+x*base[4]-b*ct*base[3])%R
        uu = (one*free[0]+x*free[1]+x*x*free[2]-a*ct*free[0])%R
        vv = (one*free[3]+x*free[4]-b*ct*free[3])%R
        known = (ap*V-bp*U)%R
        direction = (ap*vv-bp*uu)%R
        if t==r:
            assert uu.is_zero() and vv.is_zero()
            g = known.gcd(R)
            if detail:
                print("r,root,prime",r,u,ell,"degree",R.degree(),
                      "residual gcd",g.degree(),"constant",int(known[0]))
            return g.degree()
        v = -(known*ring_inv(direction,R))%R
        xi = (-(b*(U+v*uu)*q-a*(V+v*vv)*p)*di)%R
        assert ((U+v*uu+ap*xi)%R).is_zero() and ((V+v*vv+bp*xi)%R).is_zero()
        z.append(xi)
        z2.append((zz+2*x*xi)%R)
        f.append([(w+v*h)%R for w,h in zip(base,free)])
        ca.append(f[-1][0]*ct%R)
        cb.append(f[-1][3]*ct%R)
    raise AssertionError("unreachable")


def certificate(r):
    ell = 1000003
    for _ in range(100):
        roots = sorted(map(int,sqrt_mod(3*(r+1),ell,all_roots=True)))
        d = isqrt(3*(r+1))
        if roots:
            assert len(roots)==2
            if d*d==3*(r+1):
                assert roots==sorted([d%ell,(-d)%ell])
            try:
                if all(run_one(r,u,ell)==0 for u in roots):
                    return ell
            except BadPrime:
                pass
        ell = int(nextprime(ell))
    raise ArithmeticError(("no certificate",r))


def check(first,last):
    stats = Counter()
    tested = layers = 0
    for r in range(first,last+1):
        ell = certificate(r)
        stats[ell] += 1
        tested += 2*(6*r-2)
        layers += 2*r
    print("r range",first,last,"signs",2*(last-first+1))
    print("successful primes with counts",sorted(stats.items()))
    print("total algebra dimensions",tested,"total solved or tested layers",layers)
    print("All shear residuals are units; no nonzero affine translation in this range.")


if __name__=="__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--first", type=int, default=1)
    parser.add_argument("--last", type=int, default=40)
    args = parser.parse_args()
    assert 1<=args.first<=args.last
    check(args.first,args.last)
