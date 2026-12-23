"""Weighted coefficient determinants for G266-267, and an independent check of G265."""
from functools import lru_cache
from hashlib import sha256
from math import factorial as fact, lcm, prod, comb
from flint import fmpz_poly as P, fmpz_mat as M, fmpq_mat as Q, fmpq


if not __debug__:
    raise RuntimeError("Assertions required")


T=P([0,1])


def forms(n):
    out={}
    for a in range(n//4+1 if base==4 else 1):
        for l in range((n-4*a)//3+1):
            for j in range((n-4*a-3*l)//2+1):
                i=n-2*j-3*l-4*a
                term=P([fact(n)//(fact(i)*fact(j)*fact(l)*fact(a))])
                for k in range((n+base-1)//base,i+j+l+a):
                    term*=T-k
                assert term.degree()==rc(n)-cost((j,l,a))
                out[j,l,a]=term
    return out


def W(t):
    return 2*t[0]+3*t[1]+4*t[2]


def cost(t):
    return t[0]+2*t[1]+3*t[2]


def add(m,n):
    return (m[0]+n[0],m[1]+n[1],m[2]+n[2])


def rc(n):
    return n-(n+base-1)//base


@lru_cache(None)
def mon(d):
    if d<0:
        return []
    return [(i,j,k) for k in range(d//4+1 if base==4 else 1) for j in range((d-4*k)//3+1)
            for i in [(d-4*k-3*j)//2] if 2*i+3*j+4*k==d]


@lru_cache(None)
def choices(d):
    # Minimal cost rows. Gaussian pivots, take more expensive monomials first.
    cols=sorted(mon(d), key=lambda m:-cost(m))
    rows=sorted([(k,m) for k in F for m in mon(d-k)],key=lambda e:rc(e[0])+cost(e[1]))
    top=[{add(m,h):f for h,f in F[k].items() if W(h)==k} for k,m in rows]
    piv={}
    kept=[]
    for i,r in enumerate(top):
        row=[fmpq(r[c](13) if c in r else 0) for c in cols]
        for j in range(len(row)):
            if row[j]:
                if j in piv:
                    row=[x-row[j]*y for x,y in zip(row,piv[j])]
                else:
                    piv[j]=[x/row[j] for x in row]
                    kept.append(i)
                    break
    sel=[cols[j] for j in piv]
    std=[m for m in cols if m not in sel]
    R=[rows[i] for i in kept]
    deg=sum(rc(k)+cost(m) for k,m in R)-sum(map(cost,sel))
    return sel,std,R,[top[i] for i in kept],deg


def interp(row, start=0):
    # Exact Newton interpolation.
    a=[]
    fac=1
    while row:
        q,r=divmod(row[0],fac)
        assert not r
        a.append(q)
        row=[b-c for b,c in zip(row[1:],row)]
        fac*=len(a)
    f=P()
    for j in reversed(range(len(a))):
        f=f*P([-j-start,1])+a[j]
    return f


def detpoly(d):
    sel,std,R,top,bound=choices(d)
    if not sel:
        return P([1])
    def det(a):
        return M([[r[m](a) if m in r else 0 for m in sel] for r in top]).det()
    h=interp([det(a) for a in range(bound+1)])
    assert h(13)==det(13) and h(-5)==det(-5)
    return h


def configure(order):
    global base,F,maxW,rank,nz,Z,bound,start
    base=order
    mon.cache_clear()
    choices.cache_clear()
    F={i:forms(i) for i in range(12-base,11)}
    maxW,rank,nz,bound,start={4:(28,30,180,256,4),3:(24,15,75,91,5)}[base]
    Z=rc(10)-1
    assert nz==Z*rank
    top=P([1])
    pivots=free=degree=0
    for d in range(maxW+1):
        sel,std,rows,_,bnd=choices(d)
        assert set(sel).isdisjoint(std)
        assert len(sel)+len(std)==len(mon(d))
        assert not std or d<=maxW-10
        pivots+=len(sel)
        free+=len(std)
        degree+=bnd
        top*=detpoly(d)
    assert free==rank and pivots=={4:219,3:46}[base]
    assert degree+nz==bound and top.degree()==degree
    print("order",base,"pivots",pivots,"free",free,"total degree",bound,"z degree",nz,flush=True)
    return top


def projection(t):
    std=[m for d in range(maxW+1) for m in choices(d)[1]]
    assert len(std)==rank
    ones=Q([[int(m==n) for n in std] for m in std])
    proj=dict(zip(std,ones.tolist()))
    det=1
    data={k:{h:f(t) for h,f in F[k].items()} for k in F}
    for d in range(min(F),maxW+1):
        sel,_,rows,top,_=choices(d)
        a=M([[r[m](t) if m in r else 0 for m in sel] for r in top])
        det*=a.det()
        assert det
        # lower weight and free monomials
        col={add(m,h) for k,m in rows for h in data[k] if add(m,h) not in sel}
        cids={m:i for i,m in enumerate(col)}
        b=M(len(sel),len(col))
        for i,(k,m) in enumerate(rows):
            for h,f in data[k].items():
                q=cids.get(add(m,h))
                if q is not None:
                    b[i,q]=-f
        rm=Q([proj[x] for x in col])
        proj.update(zip(sel,Q(a).solve(Q(b)*rm).tolist()))
    assert len(proj)==sum(len(mon(d)) for d in range(maxW+1))
    return proj,std,det


def mats(t):
    proj,std,det=projection(t)
    rm=Q(list(proj.values()))
    pos={m:i for i,m in enumerate(proj)}
    g={m:(f-f(t))//(T-t) for m,f in F[10].items()}
    assert all(gg*(T-t)==F[10][m]-F[10][m](t) for m,gg in g.items())
    ms=[]
    assert {m:p[Z] for m,p in g.items() if p[Z]}=={(0,0,0):1}
    assert all(p.degree()<=Z-cost(m) for m,p in g.items() if p)
    for k in range(Z):
        M0=M(rank,len(proj))
        for i,m in enumerate(std):
            for h,p in g.items():
                M0[i,pos[add(m,h)]]=p[k]
        ms.append(Q(M0)*rm)
    # Each column has its own common denominator
    vs=[m.tolist() for m in ms]
    denom=[lcm(*(int(row[i].denominator) for mat in vs for row in mat)) for i in range(rank)]
    scaled=[M([[(v*denom[i]).numerator for i,v in enumerate(row)] for row in mat]) for mat in vs]
    D=prod(denom)
    scaled.append(M([[denom[j]*int(i==j) for j in range(rank)] for i in range(rank)]))
    return scaled,D,det


def evalt(t):
    Mz,D,det=mats(t)
    out=[]
    for z in range(nz+1):
        a=Mz[-1]
        for b in reversed(Mz[:-1]):
            a=a*z+b
        f,r=divmod(a.det()*det,D)
        assert not r
        out.append(f)
    p=interp(out)
    assert p[nz]==det
    return p


def direct(t,z):
    # Direct specializations of the full matrix, independent of projection.
    rows=[r for d in range(maxW+1) for r in choices(d)[2]]
    piv=[m for d in range(maxW+1) for m in choices(d)[0]]
    free=[m for d in range(maxW+1) for m in choices(d)[1]]
    col=piv+free
    assert len(col)==len(set(col))==len(rows)+rank
    M0=M(len(col),len(col))
    for i,(k,m) in enumerate(rows):
        for h,p in F[k].items():
            M0[i,col.index(add(m,h))]=p(t)
    for i,m in enumerate(free,start=len(rows)):
        for h,p in F[10].items():
            a,r=divmod(p(z)-p(t),z-t)
            assert r==0
            M0[i,col.index(add(m,h))]=a
    return M0.det()


def compute(order):
    top=configure(order)
    rows=[evalt(i+start).coeffs() for i in range(bound+1)]
    raw=[interp(list(col),start) for col in zip(*rows,strict=True)]
    assert len(raw)==nz+1 and raw[-1]==top
    assert all(f.degree()+i<=bound for i,f in enumerate(raw))
    c=raw[-1]
    for p in raw:
        c=c.gcd(p)
    norm=[p//c for p in raw]
    assert all(a==b*c for a,b in zip(raw,norm))
    assert all(p.degree()+i<=bound-c.degree() for i,p in enumerate(norm))
    for t,z in ((0,-2),(-3,2)):
        r=P([p(t) for p in raw])
        assert evalt(t)==r and direct(t,z)==r(z)
    print("exact grid",len(rows),"x",nz+1,"two extra rows and two full determinants")
    print("content",c.degree(),"primitive total degree",max(f.degree()+i for i,f in enumerate(norm)))
    if norm[-1].leading_coefficient()<0:
        norm=[-p for p in norm]
    data=str([list(map(int,q.coeffs())) for q in norm])
    print("primitive array sha256",sha256(data.encode()).hexdigest(),flush=True)
    return norm,c


def cubic():
    import cubic19
    norm,c=compute(3)
    assert c.degree()==6 and c//c.content()==(T-4)**5*(29*T-86)
    assert norm==cubic19.compute()
    print("G265 cross-check of all primitive coefficients passed")



def normalize(f,a):
    # 4^d f((a+x)/4)
    return P([int(v)<<2*(f.degree()-i) for i,v in enumerate(f.coeffs())])(P([a,1]))


def cs(norm):
    d=max(i+p.degree() for i,p in enumerate(norm))
    assert d==200 and len(norm)==181
    n=len(norm)
    rows=[normalize(p,7)*4**(d-j-p.degree()) for j,p in enumerate(norm)]
    ans=[[] for j in range(n)]
    for i in range(d+1):
        g=P([p[i] for p in rows])(P([9,1]))
        for j,r in enumerate(ans):
            r.append(g[j])
    assert all(not any(row[d-j+1:]) for j,row in enumerate(ans))
    return [P(row[d-j::-1]) for j,row in enumerate(ans)]


def shift(A,v):
    d=max(p.degree() for p in A)
    rows=[P([p[i] for p in A])(P([v,1])) for i in range(d+1)]
    return [P([p[j] for p in rows]) for j in range(len(A))]


def positive(A,shift_q):
    B=[p(P([shift_q,1])) for p in A]
    assert all(p[0]>0 and all(x>=0 for x in p.coeffs()) for p in B)
    return sum(sum(x>0 for x in p.coeffs()) for p in B)


def sign_checks(norm):
    # E*(q,x)=(4q)^200 E0((7q+1)/(4q),(9q+x)/(4q)).
    A=cs(norm)
    assert all(p.degree()==min(170,200-j) for j,p in enumerate(A))
    top=P([p[170] for p in A])
    assert top//top.content()==(98*T**2+27)**5*(140777*T**2+258804*T-10098)**10
    for r in (1,3,109):
        q=4*r+1
        t=7*r+2
        for h in (0,1,3*r-1):
            x=4*h-8*r-1
            a=sum(p(q)*x**i for i,p in enumerate(A))
            b=4**200 * sum(sum(v*t**j*q**(200-i-j) for j,v in enumerate(f.coeffs()))
                           *(t+h)**i for i,f in enumerate(norm))
            assert a==b
    print("x>=3, q>=5 positive coefficients",positive(shift(A,3),5))
    print("x=-1, q>=5 positive coefficients",positive([shift(A,-1)[0]],5))
    # x=(-5+(1-2*q)*a)/(1+a), then clear (1+a)^180.
    C=[p*P([6,-2])**j for j,p in enumerate(shift(A,-5))]
    B=[sum(C[i]*comb(180-i,j-i) for i in range(j+1)) for j in range(181)]
    assert B[-1]==sum(p*P([1,-2])**j for j,p in enumerate(A))
    print("1-2q<=x<=-5, q>=505 positive coefficients",positive(B,505))
    count=0
    for r in range(1,126):
        F=P([p(4*r+1) for p in A])
        for h in range(2*r):
            assert F(4*h-8*r-1)!=0
            count+=1
    assert count==15750
    print("r<126 remaining exact integer checks",count)


def quartic():
    norm,c=compute(4)
    h=1894*T**2-11933*T+16878
    assert c.degree()==56 and c//c.content()==(
        (23*T-49)*h*(2308*T-4949)**2*(86*T-183)**2*(2*T-1)**5*(T-3)**18*(2*T-3)**26)
    assert norm[-1]==14173478093824*h**10
    sign_checks(norm)


if __name__=="__main__":
    cubic()
    quartic()
