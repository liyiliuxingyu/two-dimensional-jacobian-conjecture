"""Independent check of G1381. Integer arithmetic, child vertices first."""
from math import gcd


def direct(m, j, p, q):
    t = (p+q)*m-1
    return j > m and (p*j % t == 0 or q*j % t == 0)


def can_split(m, j, p, q):
    return j >= 3 and gcd(m,j) != 1


def mass_sets(limit, count, allowed):
    # All ordered choices of at least one nonzero orbit, storing just total
    # mass and the (sorted) tuple of high multiplicities.
    last = {(0,())}
    states = set()
    for _ in range(count):
        now = set()
        for x, hi in last:
            for v, high in allowed:
                if x+v <= limit:
                    key = x+v, tuple(sorted(hi+(v,))) if high else hi
                    now.add(key)
        states |= now
        last = now
    return states


def passes(m,j,D,p,q):
    if direct(m,j,p,q):
        return True
    if not can_split(m,j,p,q):
        return False
    # Relaxation: at a first split, f*T and f*D' are positive integers.
    # If a child might split again, only test its gcd and budget.
    for f in range(1,m+1):
        for x in range(1,D*f):
            y = m*x-f*j
            if y <= 0 or m*x % y or gcd(x,f)!=1:
                continue
            ell = m*x//y
            if ell >= (p+q)*m or (ell-1)%f or ell%m==0:
                continue
            def good(v,b):
                num=v*x-y
                if num<0 or v==0:
                    return True
                if not 0 < b*num < f*j or (b*num)%f:
                    return False
                z=b*num//f
                return direct(v,z,p,q) or can_split(v,z,p,q)
            allowed = [(v,False) for v in range(1,1+m//f) if good(v,f)]
            totals = mass_sets(m//f,ell//f,allowed)
            for h,_ in totals:
                r=m-f*h
                if not good(r,1): continue
                if r and f==ell: continue
                if r or f>1 or any(i<h and (h-i,()) in totals for i,_ in totals):
                    return True
    return False


def vertices(p,q):
    out={}
    for d in range(2,22):
        for a in range(d+8,30):
            rows=set()
            for L in range(1,d):
                for nxt in range(a):
                    if nxt>=L and not out.get((nxt,L)): continue
                    if 0<nxt<L and L-nxt<2: continue
                    r=a-nxt
                    k=d-L
                    mult=gcd(r,k)
                    R,K=r//mult,k//mult
                    W=R*d-K*a
                    if W<R or R<=K or d*(R-K)%W: continue
                    ell=d*(R-K)//W
                    if ell>=d or (ell-1)%K or ell*L==d: continue
                    if nxt>=L and not any(R1*K<K1*R for _,R1,K1,_,_ in out[nxt,L]):
                        continue
                    allowed=[]
                    for v in range(1,mult+1):
                        J=v*(R-K)-W
                        if J<0 or J>=3 and passes(v,J,R-K,p,q):
                            allowed.append((v,J>0))
                    for z,hi in mass_sets(mult,(ell-1)//K,allowed):
                        if z==mult and (nxt>L or hi):
                            rows.add((ell,R,K,L,hi))
            if rows: out[a,d]=rows
    return out


def bounds():
    results=set()
    for p,q in [(3,2),(5,2),(7,2),(4,3)]:
        opts=vertices(p,q)
        w=p*q-p-q
        for A in range(12,30):
            if w*A*A-A+2>819: continue
            for B in range(4,A-7):
                if B==4 and (A!=12 or (p,q)!=(4,3)): continue
                if B==5 and A!=20: continue
                for t in range(2,B+1):
                    if A%t or B%t: continue
                    h=A//t
                    b=B//t
                    L=h-b
                    if L<2 or L==2 and b>1: continue
                    g=min(B-1,L//(2 if b==1 else 1))
                    for c in range(B+8,A+1):
                        if c!=A and (A%B or b!=1): continue
                        for row in opts.get((c,B),()):
                            el=row[0]
                            if el%b or el*c%B: continue
                            j=el//b
                            k=w*t*t+t-1+(t-gcd(t,j))*(j-1)
                            if B*h*(1+h*k)-2*(g-1)*A <= 819*B:
                                results.add((p,q,A,B,t,c,row))
    return sorted(results)



if __name__ == '__main__':
    rows = bounds()
    for row in rows:
        print(*row)
    assert len(rows) == 10
    # The extra cases are resolved outside this independent search.
    assert vertices(3,2)[21,9] == {(3,3,1,2,(6,))}
    extra = [r for r in rows if r[3] >= 9]
    assert len(extra) == 5
    assert {r[2:4] for r in extra} == {(21,9),(24,9),(25,10)}
    assert {(a,b,e) for _,_,a,b,_,_,e in rows if b<9} == {
        (20,5,(4,5,1,1,(2,))), (20,5,(4,5,1,1,(2,2))),
        (20,5,(4,5,1,1,(3,))), (21,7,(5,7,2,1,(2,))),
        (12,4,(3,4,1,1,(3,)))
    }
    print('Five extra rows under relaxed tests. See G1380.')
