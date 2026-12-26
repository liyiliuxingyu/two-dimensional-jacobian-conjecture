"""G1990-94. Reconstruct local branch cycles without specifying root coefficients.

A tree is () for a leaf or (characteristic index, sorted tuple of child trees).
Use I=None for the axis itself. The method is conditional on the existence of
the map germ with these data. It does not decide existence.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import gcd, lcm
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def node(h, children):
    return h, tuple(sorted(children))


@cache
def size(tree):
    return sum(map(size,tree[1])) if tree else 1


def exact(q):
    assert q.denominator == 1, q
    return int(q)


def contacts(r, char, R, I):
    """Recover the multiset of contacts from a single intersection."""
    a = r
    weights = Counter()
    for h in char:
        d = gcd(a,h)
        assert d<a
        weights[h] = a-d
        a = d
    assert a==1
    if I is None:
        assert R==r
        weights[None] = 1
        return weights
    assert I>0
    remaining = Q(r*I,R)
    active = r
    for h in char:
        if remaining<=h*active:
            break
        remaining -= h*weights[h]
        active -= weights[h]
    z = remaining/active
    result = Counter({z:1})
    for h,w in weights.items():
        result[min(z,h)] += w
    assert sum(result.values()) == r
    assert sum(h*c for h,c in result.items()) == Q(r*I,R)
    return result


def profile(e,m,j,r,char,tree,R,I=None):
    assert size(tree)==m*r and m%j==0 and gcd(e,j)==1
    data = contacts(r,char,R,I)
    levels = sorted(set(char).union(x for x in data if x is not None),reverse=True)
    result = Counter()

    def descend(T, idx, base, prev, g, copies):
        if idx==len(levels):
            assert not T
            return
        h = levels[idx]
        assert not T or T[0]<=h
        children = T[1] if T and T[0]==h else (T,)
        b = len(children)
        d0 = sum(w for z,w in data.items() if z is None or h<=z)
        d1 = sum(w for z,w in data.items() if z is None or h<z)
        n = size(T)
        H = (1+Q(h,r))*n
        q = (e-(1+Q(h,r))*base)/(H-1)
        assert q>prev
        sigma = base+n*q
        assert sigma*(1+Q(h,r))==e+q
        alpha = R/sigma
        f = ((e+q)/g).denominator
        grouped = Counter(children)
        fixed = [child for child,number in grouped.items() if number%f]
        assert len(fixed)<=1 and b%f==len(fixed)
        k0 = (alpha*g).denominator
        k1 = lcm(k0,(Q(h,r)*R).denominator)
        assert f>1 or k0==k1
        raw = d0*(H-b)-d1*(H-1)
        small = d0 if k0!=k1 and not fixed else 0
        assert 0<=small<=raw
        for length,period in ((small,k0),(raw-small,k1)):
            if length:
                nbranches = exact(sigma*length/(r*g*period))
                result[period,period*alpha] += copies*nbranches
        if I is None:
            A = (alpha*g).numerator
            assert exact(d1*(H-1))%A==0 and d0*(b-1)%A==0
        for child,cnt in grouped.items():
            off = base+(n-size(child))*q
            if cnt%f:
                descend(child,idx+1,off,q,g,copies)
                cnt -= 1
            assert cnt%f==0
            if cnt:
                descend(child,idx+1,off,q,g/f,copies*(cnt//f))

    descend(tree,0,Q(0),Q(0),Q(j),1)
    check = sum(a*c for (k,a),c in result.items())
    if I is not None:
        assert check==Q(m*I,j)
    else:
        summ = sum(h*c for h,c in data.items() if h is not None)
        assert check==Q(m*(summ-r)+1,j)
    return result


def pairs(r,n,m,e,j,roots):
    import cycles48 as C
    tree = node(n,[()]*(m*r))
    def verify(R,heights):
        I = exact(sum(heights)*Q(R,r)) if None not in heights else None
        a = C.cycles(r,e,m,j,roots,[n],R,heights)
        b = profile(e,m,j,r,[n],tree,R,I)
        assert a==b, (r,n,m,e,j,R,I,a,b)
    verify(r,[None]+[n]*(r-1))
    for R,N in product(range(1,7),range(1,10)):
        verify(R,[min(Q(r*N,R),n)]*r)
    for extra in range(1,6):
        verify(r,[n+extra]+[n]*(r-1))
    return 60


def by_prefix():
    count = 0
    for e,r in product(range(2,7),range(2,8)):
        count += pairs(r,r*(e-1)+1,1,e,1,[{Q(1,r):i+1} for i in range(r)])
    for s in range(1,11):
        count += pairs(2,3,1,2*s,1,[{Q(s,2):i} for i in (-1,1)])
        roots = [{}]+[{Q(s,3):i+1} for i in range(3)]
        for j in [1,2] if s%2 else [1]:
            count += pairs(2,3,2,3*s,j,roots)
    print("coefficient vs unlabelled",count)


def six():
    import cycles48 as C
    count = 0
    for p in range(3,100,2):
        r, h, n = 2*p,3*p,4*p+1
        tree = node(n,[node(h,[(),()])]*p)
        a = profile(6,1,1,r,[h,n],tree,r)
        D = gcd(4,5*p+1)
        expected = {(1,Q(p)):5*(p-1), ((5*p+1)//D,Q(4*p*p,D)):D//2}
        assert a==expected
        assert C.degree(a)+6 == 3*(5*p+1)//2
        if p<=15:
            roots = [{Q(1,p):i,Q(p+5,4*p):j} for i,j in product(range(1,p+1),(1,2))]
            b = C.cycles(r,6,1,1,roots,[h,n],r,[None]+[n]*(p-1)+[h]*p)
            assert a==b
        count+=1
    print("six delayed formula",count)


def seven():
    import cycles48 as C
    count = 0
    for p,m,j in product(range(4,101),[1,2,3,6],[1,3]):
        if p==6 or p%m or m%j:
            continue
        r,h,n = 2*p//m,3*p//m,(5*p-6)//m
        d = gcd(gcd(r,h),n)
        char = [h,n] + ([n+1] if d>1 else [])
        tree = node(n,[node(h,[(),()])]*p)
        actual = profile(7,m,j,r,char,tree,r)
        k=m//j
        D0,D1=gcd(2*p//k,3),gcd(2*p//k,3*(p-1))
        expect = Counter()
        expect[k,Q(p-1,j)] += 6*p//m-7*d
        expect[3//D0,Q(2*p,m*D0)] += D0//j
        expect[3*(p-1)//D1,Q(2*p*(p-1),m*D1)] += D1//j
        if d>1:
            val=m*(r+n+1)-1
            u=gcd(7,val)
            expect[7*k//u,Q(val,u*j)] += (d-1)*u
        assert actual==expect,(p,m,j,actual,expect)
        assert C.degree(actual)*j+7*m==9*p
        count+=1
    print("seven delayed formula and quotient",count)


def delayed_arcs():
    import cycles48 as C
    count = 0
    roots = [{Q(1,3):i,Q(2,3):a} for i,a in product(range(1,4),(-1,1))]
    tree = node(13,[node(9,[(),()])]*3)
    for R,N in product(range(1,13),range(1,32)):
        z = Q(6*N,R)
        cases = [[min(z,9)]*6]
        if R%2==0 and z>9:
            cases.append([9]*3+[min(z,13)]*3)
        if R%6==0 and z>13:
            cases.append([9]*3+[13]*2+[z])
        for hs in cases:
            I = exact(sum(hs)*Q(R,6))
            a = profile(6,1,1,6,[9,13],tree,R,I)
            assert a==C.cycles(6,6,1,1,roots,[9,13],R,hs)
            count+=1
    print("G460 other arcs, complete profiles",count)


if __name__=="__main__":
    by_prefix()
    six()
    seven()
    delayed_arcs()
