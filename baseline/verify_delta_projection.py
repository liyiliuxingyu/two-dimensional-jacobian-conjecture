"""Exact spanning and projection for a marked critical point on the fourth-contact Delta locus.

All rows are ideal elements. Selection of pairs only affects speed and the
strength of the bound. We never infer a Gröbner basis from a stopping rule.
"""
from functools import cache
from math import gcd,lcm
import sympy as sp
from verify_seven_orbits import A,C,U,V,W,series_data,divides,shift

from itertools import product
from verify_fifth_projection import b,variables,key,plus,diff,multiple,primitive,cancel
from fast_characteristic import integer_charpoly

def initial_rows():
    x,y,jets=series_data()
    def der(z):return sum(i*z[i]*b**(i-1) for i in range(1,len(z)))
    # x'(b) has coefficient 1 on V. Write U as 1 + the fourth variable.
    v0=sp.expand(V-der(x))
    assert not v0.has(V)
    delta=der(x).diff(b)*der(y).diff(b,2)-der(y).diff(b)*der(x).diff(b,2)
    for e in [der(y)-sp.Rational(3,2)*(b**3+A*b+C)*der(x)]+jets[:3]+[delta]:
        p=sp.Poly(e.subs(V,v0).subs(U,U+1),*variables,domain=sp.QQ)
        yield primitive({k:int(v) for k,v in p.clear_denoms(convert=True)[1].terms()})

def leading_rows():
    basic=[];rows={};queue=[];done=set()
    def step(row):
        while row:
            k=max(row,key=key)
            if k not in rows:
                d=next((d for d in basic if divides(d,k)),None)
                if d is None:break
                rows[k]=multiple(rows[d],diff(k,d))
            row=cancel(row,rows[k],k)
            if row and max(row.values()).bit_length()>2500:row=primitive(row)
        if not row:return
        assert all(key(m)[0]%4==key(k)[0]%4 for m in row)
        rows[k]=primitive(row)
        used=[]
        for a in basic:
            z=tuple(max(i,j) for i,j in zip(a,k))
            if sum(a)+sum(k)==sum(z):continue
            if any(divides(w,z) and w!=z for w in used):continue
            used.append(z)
            queue.append((key(z),z,a,k))
        basic.append(k)
    for row in initial_rows():step(row)
    while queue:
        queue.sort(reverse=True)
        degree=queue[-1][0][0]
        while queue and queue[-1][0][0]==degree:
            _,z,a,k=queue.pop()
            done.add((a,k))
            def seen(i,j):return (i,j) in done or (j,i) in done
            if any(divides(c,z) and seen(a,c) and seen(k,c)
                   for c in basic if c!=a and c!=k):continue
            step(cancel(multiple(rows[k],diff(z,k)),multiple(rows[a],diff(z,a)),z))
        if degree>=30:break
    long_powers=[min(m[i] for m in basic if m[i]==sum(m)) for i in range(5)]
    assert long_powers==[8,7,7,4,4] and len(basic)==150
    return {m:rows[m] for m in basic}

def reduction_matrix(rows):
    seen=set()
    def build(m,i):
        if any(divides(k,m) for k in rows):return
        seen.add(m)
        for j in range(i,5):build(shift(m,j),j)
    build((0,)*5,0)
    words=sorted((m for m in seen if key(m)[0]%4==0),key=key)
    assert len(seen)==416 and len(words)==104
    @cache
    def reduce_monomial(m):
        if m in seen:return {m:1},1
        d=next(d for d in rows if divides(d,m))
        row=multiple(rows[d],diff(m,d))
        terms=[(reduce_monomial(v),c) for v,c in row.items() if v!=m]
        den=lcm(*(r for (_,r),c in terms))
        out={}
        for (r,q),c in terms:
            u=den//q*c
            for a,h in r.items():out[a]=out.get(a,0)-u*h
        den*=row[m]
        g=gcd(*out.values(),den)
        return {a:h//g for a,h in out.items() if h},den//g
    reduced=[reduce_monomial(shift(m,3)) for m in words]
    assert all(set(r).issubset(words) for r,q in reduced)
    den=lcm(*(q for r,q in reduced))
    # shift(m,3) multiplies by U-1, so add the identity.
    mat=[[r.get(k,0)*(den//q)+den*int(m==k) for k in words]
         for m,(r,q) in zip(words,reduced)]
    return mat,den

def origin_jet():
    # The full origin jet modulo m^6, split into the four weight classes.
    mon=[m for m in product(range(6),repeat=5) if sum(m)<=5]
    assert len(mon)==252
    rows=list(initial_rows())
    assert all(sum(m)>0 for r in rows for m in r)
    matrices=[[] for _ in range(4)]
    cols=[[m for m in mon if key(m)[0]%4==i] for i in range(4)]
    for row in rows:
        d=key(next(iter(row)))[0]%4
        assert all(key(m)[0]%4==d for m in row)
        for m in mon:
            i=(d+key(m)[0])%4
            shifted=multiple(row,m)
            v=[shifted.get(w,0) for w in cols[i]]
            if any(v):matrices[i].append(v)
    sizes=[len(c) for c in cols]
    ranks=[sp.Matrix(M).rank() for M in matrices]
    assert [x-y for x,y in zip(sizes,ranks)]==[6,6,6,6]
    print("Origin jet columns and ranks", sizes, ranks, "total length",sum(sizes)-sum(ranks),flush=True)

def check():
    origin_jet()
    rows=leading_rows()
    mat,den=reduction_matrix(rows)
    print("150 rows. Spanning bounds 416 and 104.",flush=True)
    coeff=integer_charpoly(mat)
    raw=sp.Poly.from_list([c*den**i for i,c in enumerate(coeff)][::-1],U)
    target=raw.primitive()[1]
    f=target.exquo(sp.Poly((U-1)**6,U))
    assert f.degree()==98
    mod=f.set_modulus(757)
    assert mod.degree()==98 and mod.is_irreducible
    print("Characteristic polynomial up to a nonzero factor: (U-1)^6 K98.")
    print("K98 irreducible modulo 757. Leading coefficient",f.LC())
    return f

if __name__=="__main__":check()
