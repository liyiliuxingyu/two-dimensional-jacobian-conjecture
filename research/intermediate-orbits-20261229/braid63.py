"""Filter G3708 arithmetically and act by actual Hurwitz moves on four meridians."""
from itertools import product
from math import gcd

one = tuple(range(3))
swaps = [(1,0,2),(2,1,0),(0,2,1)]


def mul(a,b):
    return tuple(a[b[j]] for j in range(3))


def total(colors):
    out = one
    for color in colors:
        out = mul(out,color)
    return out


def move(lst,i):
    # Bijective braid generator, using that all entries are involutions.
    a,b = lst[i:i+2]
    lst[i:i+2] = [mul(mul(a,b),a),a]


def twist(values, outer, inner):
    v = list(values)
    for _ in range(outer*4):
        for i in range(3):
            move(v,i)
    for _ in range(2*inner):
        move(v,0)
        move(v,2)
    assert total(v)==total(values)
    return tuple(v)


allowed = [v for v in product(swaps,repeat=4)
           if total(v)!=one and total(v) not in swaps]
assert len(allowed)==54
for steps in [(53,0),(50,3),(3,0),(0,3)]:
    count = sum(twist(t,*steps)==t for t in allowed)
    assert count == (0 if steps[0]%3 else 54)
    print("outer inner fixed total",*steps,count,len(allowed))


def types(n):
    q = n//2
    for p in ([n] if n%2 else [n-2,n-1]):
        if gcd(p,q)==1:
            yield p,q


for n in range(6,10):
    for p,q in types(n):
        A = (p-1)*(q-1)
        def Q(K,c):
            return 2*(A-2)*K*K-(n-1)*((n-4)*K+2*(n-2)*(n-1)-(3*n-4)*c)
        single = (A-1)*16-4-(n-1)*(n-4)-(n-1)*(n-2)*(n-3)
        assert 16*(A-2)>(n-1)*(n-4)
        assert Q(4,2)>0 and Q(6,1)>0 and ((single<0)==(n==9))
        print("n p q Q42 Q61 gap",n,p,q,Q(4,2),Q(6,1),single)

assert [i for i in range(1,53) if i%4==2 and 364+2*(53-i)<=376]==[50]
print("The only earlier two-pair split index is 50.")
