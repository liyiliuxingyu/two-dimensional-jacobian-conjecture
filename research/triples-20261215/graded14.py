"""G196. Symbolic pivots and exact weighted homogeneous tests for G150."""
from functools import lru_cache
from itertools import combinations
from math import isqrt
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")


def symbolic():
    n, i, y, g, z, h, q, x = sp.symbols("n i y g z h q x")
    lam = y / 4
    E = z + h
    D = lam*z*z + g*z*h - h*h/4
    F = sp.expand(16*((2*n*z*D.diff(z)-3*D)*D
                       + (3*E*(E-h))*D/2 - 3*E**4/16 + 3*h*E**3/8))
    N = 3*(y-1)**2/(4*y**2)
    assert sp.expand(F.coeff(z, 4) - (4*n-3)*y**2-6*y+3) == 0
    assert sp.cancel(F.coeff(z, 3).subs(n, N)
                     + 6*(y-1)*((y+3)*g-y)*h/y) == 0
    c = 3*(y+1)*(y**3+5*y**2+11*y-9)/(y*(y+3)**2)
    assert sp.cancel(F.coeff(z, 2).subs({n:N, g:y/(y+3)})-h**2*c) == 0
    # Variation of d_i at weight 2n+i. z=w^n, x=w^i, h=0.
    d = lam*z*z+q*x
    td = 2*n*lam*z*z+i*q*x
    v = sp.expand(16*d*(2*td-3*d)+24*z*z*d).coeff(x, 1).coeff(q, 1).coeff(z, 2)
    assert sp.expand(v-16*(4*n+2*i-6)*lam-24) == 0
    last = v.subs(i, 1)+16*lam-12
    assert sp.cancel(last.subs(n, N)-12/y+12) == 0
    a,b,u,v = sp.symbols("a b u v")
    assert sp.expand(sp.resultant(q*h*h+a*h+b, u*h+v,h)-(q*v*v-a*u*v+b*u*u)) == 0
    print("G196 pivots, eta quadratic and linear resultant checked", flush=True)
    # eta=0, E=w^n+w^(n-1). Solve at the high end in Q(y).
    L = [y/4]
    for j in range(1,5):
        t = 4*N-j
        num = ((t-3)*sum(L[a]*L[j-a] for a in range(1,j))
               + sp.Rational(3,2)*(2*L[j-1]+(L[j-2] if j>=2 else 0))
               - sp.Rational(3,16)*sp.binomial(4,j))
        L.append(sp.factor(-num/(2*(t-3)*L[0]+sp.Rational(3,2))))
    P = lambda j: j*y*y+3*y-3
    A = 108*(y-sp.Rational(1,2))**2+36*y**3-66*y**4-18*y**5+3*y**6+2*y**7
    B = 54-162*y+72*y**2+54*y**3-15*y**4+75*y**5-2*y**6-17*y**7+y**8
    assert sp.cancel(L[2]+3/(4*(4*N-7))-3*y*A/(4*P(1)**2*P(2)*(4*y*y+6*y-3)))==0
    assert sp.cancel(L[4]+3*y**7*B/(2*(y*y+y-1)*P(1)**4*P(2)**2*P(4)))==0
    for poly in (A,B):
        tail = sum(abs(c)*sp.Rational(3,8)**j for (j,),c in sp.Poly(poly,y).terms() if j>=3)
        assert tail<4
    print("G196 binomial exclusion: high recurrence and both tail bounds checked",flush=True)


BASE = 128


def equations(n,p,lam,weights,odd=False):
    """Keys encode exponents, lowest digit = eta. No exponent reaches BASE."""
    assert 4*n < BASE and p>4*n and sp.isprime(p)
    assert (16*(4*n-3)*lam**2 + 24*lam - 3) % p == 0
    assert (32*(4*n-3)*lam + 24) % p
    assert all(0<u<=n-2 for u in weights) and len(set(weights)) == len(weights)
    if odd:
        assert n%2 and all(u%2==0 for u in weights)
    E = [{} for _ in range(n+1)]
    E[0], E[n] = {1:1}, {0:1}
    for j,u in enumerate(weights):
        E[n-u] = {BASE**(1+j):1}
    D = [{} for _ in range(2*n+1)]
    D[0], D[2*n] = {2: -pow(4,-1,p)%p}, {0:lam}

    def add(X,Y,Z,a=1,shift=0):
        for m,b in Y.items():
            v,ab = m+shift,a*b
            for j,d in Z.items():
                X[j+v] = X.get(j+v,0)+ab*d

    def red(X):
        return {m:b%p for m,b in X.items() if b%p}

    def mul(X,Y):
        R = [{} for _ in range(4*n+1)]
        for i,f in enumerate(X):
            if not f:
                continue
            for j,g in enumerate(Y):
                if g:
                    add(R[i+j],f,g)
        return [red(f) for f in R]

    E2 = mul(E,E)
    E3 = mul(E,E2)
    E4 = mul(E,E3)

    def residual(t):
        # (theta-3)D^2, using the TOTAL degree t of each coefficient.
        out = {m:-3*a for m,a in E4[t].items()}
        add(out, E[0], E3[t], 6)
        if t>=1:
            add(out,D[1],E2[t-1],-12)
            if t<=2*n+1:
                add(out,D[1],D[t-1],16)
        if 2<=t<=n+2:
            add(out,D[2],E[t-2],-8,1)
        if t==3:
            add(out,D[1],D[2],-16)
        for i in range(max(0,t-2*n),min(t,2*n)+1):
            j=t-i
            add(out,D[i],D[j],16*(t-3))
            add(out,D[i],E2[j],24)
            if j<=n:
                add(out,D[i],E[j],-24,1)
        return red(out)

    assert not residual(4*n)
    for i in range(2*n-1,0,-1):
        t=2*n+i
        a=(16*(4*n+2*i-6)*lam+24 if i!=1 else 16*(4*n-3)*lam+12)%p
        c=residual(t)
        D[i]={0:1}
        assert 0 not in c and a and residual(t)==c|{0:a}
        D[i]={m:-b*pow(a,-1,p)%p for m,b in c.items()}
        assert not residual(t)
    assert all(not residual(i) for i in range(4))
    F=residual(2*n)
    y=4*lam%p
    assert F[2]==3*(y+1)*(y**3+5*y**2+11*y-9)*pow(y*(y+3)**2,-1,p)%p
    if odd:
        b=F.pop(2)
        assert all(m%BASE==0 for m in F)
        H={m:-v*pow(b,-1,p)%p for m,v in F.items()}
        w=tuple(u//2 for u in weights)
    else:
        w=(n,)+weights
    rows=[]
    for t in range(2*n-int(odd),3,-1):
        f=residual(t)
        degree=4*n-t
        if odd:
            j=t%2
            assert all(m%BASE in (j,j+2) for m in f)
            a={m-j:v for m,v in f.items() if m%BASE==j}
            b={m-j-2:v for m,v in f.items() if m%BASE!=j}
            add(a,b,H)
            f={m//BASE:v for m,v in red(a).items()}
            degree=(degree-n*j)//2
        assert all(sum((m//BASE**i%BASE)*u for i,u in enumerate(w))==degree and
                   m<BASE**len(w) for m in f)
        rows.append((degree,f))
    return w,rows


@lru_cache(None)
def monomials(w,d):
    if d<0:
        return []
    if not w:
        return [0] if d==0 else []
    return [i+BASE*j for i in range(d//w[0]+1) for j in monomials(w[1:],d-i*w[0])]


def check(w,rows,d,p):
    from flint import nmod_mat
    assert max(w)<=d<BASE
    cols={m:i for i,m in enumerate(monomials(w,d))}
    nr=sum(len(monomials(w,d-t)) for t,f in rows if f)
    nc=len(cols)
    assert nr>=nc>0 and nr*nc<120000000
    A=nmod_mat(nr,nc,p)
    i=0
    for t,f in rows:
        if not f:
            continue
        for m in monomials(w,d-t):
            for u,a in f.items():
                A[i,cols[m+u]]=a
            i+=1
    assert i==nr
    rank=A.rank()
    print("weights",w,"degree",d,"matrix",nr,nc,"rank",rank,flush=True)
    monomials.cache_clear()
    return nc==rank


def certify(n,p,roots,requirements,known,odd):
    if isqrt(3*n)**2 == 3*n:
        assert len(set(roots))==2
    else:
        assert len(roots)==1
    total=(n-3)//2 if odd else n-2
    constraints=list(known)
    for k,h,d in requirements:
        count=0
        for I in combinations(range(1,k+1),h-1):
            if any(sum(i<=j for i in I)<l for j,l in constraints):
                continue
            support=tuple(range(total,k,-1))+I[::-1]
            assert all(d%i==0 for i in range(1,known[0][0]+1))
            count+=1
            for lam in roots:
                print("n",n,"lambda",lam,"p",p,"support",support,flush=True)
                w,r=equations(n,p,lam,tuple(i*(2 if odd else 1) for i in support),odd)
                assert check(w,r,d,p)
        assert count
        print("n",n,"first",k,"need",h,"degree",d,"sets",count,flush=True)
        constraints.append((k,h))


if __name__=="__main__":
    symbolic()
    certify(11,67,(43,),[(4,2,57),(6,3,52),(7,4,53),(9,5,48)],[(1,1)],False)
    certify(27,127,(19,59),[(7,4,40),(9,5,40),(11,6,38)],[(2,1),(5,3)],True)
