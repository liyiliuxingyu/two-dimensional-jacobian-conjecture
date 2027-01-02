"""Independent long division of the critical fraction at infinity over Q."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from collections import Counter

# A vector key records x,z,t degrees. z^(q-1) is reduced before x^m.
def inc(P, key, c):
    P[key] = P.get(key,0)+c
    if P[key] == 0:
        del P[key]


def check(q,m,R,S,c):
    d,e = max(R), max(S)
    assert 2*e <= d and e > 0 and m>q>=3 and gcd(m,q)==1
    assert all(0<j<=q-2 and q*i+j*m<q*m for i,j in c)
    Q = {0: -5, 1: 4, m-2: 7}
    rx, rz = {}, {}
    for k, val in S.items():
        inc(rx,(0,0,k),-val)
    for i,val in Q.items():
        inc(rx,(i,0,0),-val)
    for (i,j),val in c.items():
        inc(rx,(i,j,0),(1-F(j,q))*val)
        inc(rz,(i,j-1,0),-F(j,q)*val)

    @lru_cache(None)
    def reduce_pair(i,j):
        if j >= q-1:
            j -= q-1
            rule = rz
        elif i >= m:
            i -= m
            rule = rx
        else:
            return {(i,j,0):1}
        out = {}
        for (a,b,k),v in rule.items():
            for (x,z,l),w in reduce_pair(i+a,j+b).items():
                inc(out,(x,z,l+k),v*w)
        return out

    def mul(A,B):
        P = {}
        for (i,j,k),v in A.items():
            for (a,b,l),w in B.items():
                for (x,z,n),h in reduce_pair(i+a,j+b).items():
                    inc(P,(x,z,k+l+n),v*w*h)
        return P

    def add(A,B):
        P = A.copy()
        for key,v in B.items():
            inc(P,key,v)
        return P

    def times(A,v):
        return {key:c*v for key,c in A.items() if c*v}

    def mono(k):
        return (0,0,k)

    def pol(P):
        return {mono(k):v for k,v in P.items() if v}

    def diff(P):
        return {mono(k-1):k*v for k,v in P.items() if k and v}

    def series(num,den,last):
        # Solve (R(t)-x) V = numerator by back substitution. Scalar
        # division uses the same method with denominator R or R^2.
        hi = max(k for i,j,k in den)
        lead = F(den[mono(hi)])
        assert all(k < hi for i,j,k in den if i or j)
        rest, ans = num.copy(), {}
        for k in range(max(k for i,j,k in num)-hi,last-1,-1):
            top = {(i,j,k):v/lead for (i,j,r),v in rest.items() if r==hi+k}
            ans.update(top)
            rest = add(rest, times(mul(top,den),-1))
            assert all(r < hi+k for i,j,r in rest)
        assert add(num,times(mul(ans,den),-1)) == rest
        return ans

    U = {(m-1,0,0):m}
    for i,v in Q.items():
        if i:
            inc(U,(i-1,0,0),i*v)
    for (i,j),v in c.items():
        if i:
            inc(U,(i-1,j,0),-i*v)
    x = {(1,0,0):1}
    rp = diff(R)
    Z = add(mul(rp,U),diff(S))
    H = add(pol(R),times(x,-1))
    L = d-e+1
    Phi = series(mul(Z,Z), H, -L-2)
    a = series(mul(rp,rp),pol(R),-L)
    b = series(mul(rp,rp),mul(pol(R),pol(R)),-L)

    @lru_cache(None)
    def row(i,j):
        rr = {}
        for u in range(m):
            for v in range(q-1):
                if q*u+m*v+q*i+m*j < q*(m-1)+m*(q-2):
                    continue
                for (x0,z0,k),value in reduce_pair(u+i,v+j).items():
                    if (x0,z0) == (m-1,q-2):
                        assert k==0
                        rr[u,v]=value
        return rr

    def pairing(P,lin):
        result = {}
        for (i,j,k),value in P.items():
            if (i,j) in lin:
                inc(result,k,value*lin[i,j])
        return result

    UU = mul(U,U)
    xUU = mul(x,UU)
    count = 0
    for i in range(m):
        for j in range(q-1):
            if q*i+m*j >= (q-2)*m:
                continue
            test = row(i,j)
            A,B = pairing(UU,test),pairing(xUU,test)
            assert set(A)<= {0} and set(B)<= {0} and not pairing(U,test)
            actual = pairing(Phi,test)
            for k in range(-L,0):
                pred = a.get(mono(k),0)*A.get(0,0)+b.get(mono(k),0)*B.get(0,0)
                assert actual.get(k,0)==pred
                count += 1

    if d == 2:
        assert S == {1: 1} and 1 not in R
        at_top = pairing(Phi,row(0,q-2))
        assert at_top[-1] == -4*m*(m-1)
        # This coefficient is independent of the chosen scalar c0.
        w = max(F(i,q-j) for i,j in c) + F(1,5*q**3)
        l,b0 = max(c,key=lambda z:z[0]+w*z[1])
        assert l >= 1
        expected = 4*(1-2*m)*(m*(1-F(b0,q))-l)*c[l,b0]
        for c0 in (0,3,-7):
            val = R[2]*Phi.get((l,b0,-3),0)+(R.get(0,0)-c0)*Phi.get((l,b0,-1),0)
            assert val == expected != 0
    return count


tables = [
    ({2:2,0:-3},{1:1}), ({3:1,2:3,1:-1,0:2},{1:2,0:1}),
    ({4:-2,3:1,1:7,0:4},{2:3,1:1,0:-1}),
    ({6:1,5:-2,2:3,1:4},{3:1,1:-2,0:5})]
total = Counter()
for q in range(3,10):
    n = rows = 0
    for m in range(q+1,q+4):
        if gcd(q,m) != 1:
            continue
        for c in [{(1,1):3, (0,q-2):-1},
                  {(1,q-2):4, ((m*(q-1)-1)//q,1):-2, (0,1):1}]:
            for R,S in tables:
                val=check(q,m,R,S,c)
                rows += val
                n += 1
                total[max(R),max(S)] += 1
    print("q",q,"models",n,"matched coefficients",rows)
    total["rows"] += rows
print("cases by (d,e), including exact formal tests outside coprimality of d",dict(total))
