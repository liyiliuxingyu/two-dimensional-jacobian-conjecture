"""G125. Integer filters only, for the single outer component in row 8."""
from itertools import combinations, combinations_with_replacement, product
from math import gcd

if not __debug__:
    raise RuntimeError("Please enable assertions.")


def axes(s,j,c):
    # data for one axis: differences d of center multiplicities, delta, ord t.
    if c == 0:
        if j == 1:
            yield (0,0,0),0,None
        return
    for d in product(range(-c,c+1,2),repeat=3):
        loss = [c*c+x*x-2*c for x in d]
        assert all(z%4 == 0 for z in loss)
        delta = (j-1)*(c-1)-sum(loss)//4
        if delta < 0:
            continue
        if j > 1:
            a = min(a for a in range(2,j+1) if j%a == 0)
            if a*(1+s*a)*(2*delta+j-1) >= 6*j*j*(a-1):
                continue
        for h in range(1,c+1):
            g = gcd(h,j)
            if 2*delta+j-1 < (j-g)*h+(g-1)*(h+1):
                continue
            if g == 1 and 2*delta+j-1 != (j-1)*h:
                continue
            yield d,delta,h


def sums_ok(weights,ds):
    for column in zip(*ds):
        total = sum(s*d for s,d in zip(weights,column))
        if total == 0:
            continue
        if total != 2 or any(d and (s,d)!=(2,1) for s,d in zip(weights,column)):
            return False
    return True


def pairs_ok(degrees,ds,hs):
    # A constant t-section forces the entire t-contact to be at infinity.
    if None in hs and any(c and h!=c for (_,_,c),h in zip(degrees,hs)):
        return False
    for i,k in combinations(range(len(degrees)),2):
        (_,j,c),(_,J,C) = degrees[i],degrees[k]
        num = 3*c*C+sum(x*y for x,y in zip(ds[i],ds[k]))
        assert num%2 == 0
        I = j*C+J*c-num//2
        if I < 0:
            return False
        if not I or not c or not C:
            continue
        a,b = j*hs[k],J*hs[i]
        if I < min(a,b) or (I > min(a,b) and a!=b):
            return False
    return True


def candidates():
    for n in range(1,5):
        for ss in combinations_with_replacement(range(1,5),n):
            if sum(ss)>4:
                continue
            for js in product(*(range(1,7//s+1) for s in ss)):
                if sum(s*j for s,j in zip(ss,js))!=7:
                    continue
                for cs in product(*(range(4//s+1) for s in ss)):
                    if sum(s*c for s,c in zip(ss,cs))!=4 or cs.count(0)>1:
                        continue
                    data = tuple(zip(ss,js,cs))
                    if data!=tuple(sorted(data)):
                        continue
                    for opts in product(*(axes(*a) for a in data)):
                        ds,delta,hs = zip(*opts)
                        if sums_ok(ss,ds) and pairs_ok(data,ds,hs):
                            yield data,ds,delta,hs


def main():
    rows = list(candidates())
    assert len(rows)==8
    zero = (0,0,0)
    expected = [
        (((1,1,0),(1,6,4)),(zero,zero),(0,9),(None,4)),
        (((1,5,4),(2,1,0)),(zero,zero),(6,0),(4,None)),
    ]
    for d in product((-2,0,2),repeat=3):
        if sum(map(abs,d))==2:
            expected.append((((1,1,0),(1,3,2),(1,3,2)),
                             (zero,d,tuple(-z for z in d)),(0,1,1),(None,2,2)))
    assert set(rows)==set(expected)
    print('G125: 8 labelled candidates in three types.')
    for row in (expected[0],expected[1],expected[2]):
        print(*row)
    print('G125: the exclusions of these three types are proved in the text.')


if __name__ == '__main__':
    main()
