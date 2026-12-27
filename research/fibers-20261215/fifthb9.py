"""G130. Local integer constraints and the leading rational function in row 5."""
from itertools import combinations, combinations_with_replacement, product
from math import gcd

import sympy as S

if not __debug__:
    raise RuntimeError("Enable Python assertions.")


def options(s,j):
    # n,k at the two off-section centers. m,l at the two ordinary centers.
    for n,k in product(range(2),repeat=2):
        if (n or k) and s>1:
            continue
        for m in range(j+n-k+1):
            l = j+n-k-m
            mm = (j-n,m,l,k,n,k)
            d2 = 2*j*j-sum(x*x for x in mm)
            kd = -2*j+n+k
            assert (d2+kd)%2==0
            delta = 1+(d2+kd)//2
            if delta<0:
                continue
            if j==1:
                if delta==0:
                    yield mm,delta,1
                continue
            a = min(a for a in range(2,j+1) if j%a==0)
            if a*(1+s*a)*(2*delta+j-1)>=6*j*j*(a-1):
                continue
            for r in range(1,j+1):
                g = gcd(r,j)
                if g==1 and (j-1)*r!=2*delta+j-1:
                    continue
                if (j-g)*r+(g-1)*(r+1)>2*delta+j-1:
                    continue
                yield mm,delta,r


def candidates():
    for N in range(1,5):
        for ss in combinations_with_replacement(range(1,5),N):
            if sum(ss)>4:
                continue
            for js in product(*(range(1,6//s+1) for s in ss)):
                if sum(s*j for s,j in zip(ss,js))!=6:
                    continue
                if list(zip(ss,js))!=sorted(zip(ss,js)):
                    continue
                for v in product(*(options(s,j) for s,j in zip(ss,js))):
                    ms,ds,ls = zip(*v)
                    sums = tuple(sum(s*m for s,m in zip(ss,a)) for a in zip(*ms))
                    if sums==(5,4,2,1,1,1):
                        if any(m[1]-m[2]!=int(s==2) for s,m in zip(ss,ms)):
                            continue
                    elif sums!=(5,3,3,1,1,1):
                        continue
                    I = []
                    for i,k in combinations(range(N),2):
                        a = 2*js[i]*js[k]-sum(x*y for x,y in zip(ms[i],ms[k]))
                        u,vv = js[i]*ls[k],js[k]*ls[i]
                        if a<min(u,vv) or (u!=vv and a!=min(u,vv)):
                            break
                        I.append(a)
                    else:
                        yield ss,js,ms,ds,ls,tuple(I)


def positive(js,ms):
    H = S.Matrix([[4*sum(x*y for x,y in zip(mi,mj))-5*i*j
                   for j,mj in zip(js,ms)] for i,mi in zip(js,ms)])
    return all(H[:k,:k].det()>0 for k in range(1,len(js)+1))


def leading():
    t,B,C,D,E,F,G = S.symbols('t B C D E F G')
    x = t**2+D*t+E+F/t+G/t**2
    y = t+B+C/t
    eq = S.Poly(S.expand(t**4*(2*S.diff(x,t)*y-3*S.diff(y,t)*x)-(t-1)**6),t)
    gb = S.groebner(eq.all_coeffs(),D,E,F,G,B,C,domain=S.QQ)
    assert len(gb)==6
    assert all(q==u+p and not p.free_symbols-{C}
               for u,q in zip((D,E,F,G,B),gb) for p in [q-u])
    assert S.expand(7*gb[-1]-(C-1)**4*(7*C**2+13*C+7))==0
    assert gb[-2].subs(C,1)==B+2
    print('G130: leading elimination', S.factor(7*gb[-1]))


if __name__ == '__main__':
    rows = list(candidates())
    keep = [r for r in rows if positive(r[1],r[2])]
    assert len(rows)==28 and len(keep)==15
    assert all(set(r[0])=={1} for r in keep)
    profiles = sorted(set((j,d,l,I) for s,j,m,d,l,I in keep))
    assert profiles==[
        ((1,5),(0,6),(1,4),(4,)),
        ((2,4),(0,2),(1,2),(8,)),
        ((3,3),(0,0),(1,1),(10,)),
        ((3,3),(1,1),(2,2),(8,)),
        ((6,),(9,),(2,),()),
        ((6,),(9,),(3,),()),
        ((6,),(9,),(4,),()),
    ]
    print('G130: 28 local candidates, 15 after projection, 7 profiles.')
    for z in profiles:
        print(*z)
    leading()
    print('These necessary conditions do not imply existence.')
