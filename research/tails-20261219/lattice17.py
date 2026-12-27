"""G226. Unimodularity and adjunction before listing individual axes."""
from collections import Counter
from math import isqrt
from cycle17 import post_ruling, certificate
from fractions import Fraction as Q


def is_even_det(A, n):
    """Necessary for an even definite orthogonal complement of rank n."""
    assert n>=0 and A==int(A) and A>0
    A=int(A)
    if n==0:
        return isqrt(A)**2==A
    if n%2:
        return A%2==0
    return A%4 in (0,(-1)**(n//2)%4)


def survivors():
    for label,row,rec,G,top in post_ruling():
        if certificate(label,G)[0]<1:
            yield label,row,rec,G,top


def ranks(G,top):
    for b in range(G.minrank,top+1):
        A=abs(G.det)*(G.proj-10+G.n+b)
        assert A==abs(G.det)*(G.bound-G.weight+b)
        if 2*(G.weight-b) <= G.H*(G.c-2):
            reason="adjunction"
        elif not is_even_det(A,b-1):
            reason="determinant"
        else:
            reason="next"
        yield b,int(A),reason


def inspect():
    counts=Counter()
    for label,row,rec,G,top in survivors():
        print(label,G.data,G.H,G.c,G.weight,G.n,G.det,G.bound,list(ranks(G,top)))
        for b,A,why in ranks(G,top):
            counts[why]+=1
    print(sorted(counts.items()))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    inspect()
