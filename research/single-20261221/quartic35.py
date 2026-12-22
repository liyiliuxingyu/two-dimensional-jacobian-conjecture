"""G922. Weighted rank for N=8 in the quartic-parameter problem (G762).
The large replay additionally checks the sorted multiplication indices at
all weights. The normal invocation checks inputs and smaller reference ranks.
"""
from pathlib import Path
import sys
import argparse
from math import isqrt
from sympy import isprime

base = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(base / k) for k in ("vertical-20261220","six-20261221")]
from rank28 import obstruction, mons, flint_rank
from graded34 import graded, monomials


def check(n,p,r):
    assert isprime(p) and p>4*n
    assert ((3-4*n)*r*r-6*r+3)%p==0
    assert all((2*(3-4*n+i)*r-6)%p for i in range(1,2*n-1))
    assert ((4*n-3)*r+3)%p
    return obstruction(n,r,p)


if __name__ == "__main__":
    assert __debug__
    parser=argparse.ArgumentParser()
    parser.add_argument("--large", action="store_true")
    args=parser.parse_args()
    n,p,r,h=8,71,34,60
    w,e,g,rows = check(n,p,r)
    assert isqrt(12*n)**2!=12*n and h==4*(2*n-1)
    assert len(e)==41 and mons(w,h)==monomials(w,h)
    assert len(mons(w,h))==39822 and g
    if args.large:
        print("N,p,r",n,p,r,"eq",len(e),"weight",h,"cols",len(mons(w,h)),flush=True)
        result=graded(w,e,p,h,True)
        print("result",result,flush=True)
        assert result==(0,[4227,5524])
    else:
        print("N p lambda generators rows columns",n,p,r,len(e),
              sum(len(mons(w,h-i)) for i,_ in e),len(mons(w,h)))
        print("denominators",[(2*(3-4*n+i)*r-6)%p for i in range(1,2*n-1)],
              ((4*n-3)*r+3)%p)
        print("gamma terms",len(g),"weight",2*n-1)
        for n,h in [(3,14),(4,19),(5,27),(6,36)]:
            for p in range(53,160):
                if not isprime(p):
                    continue
                roots=[u for u in range(p) if ((3-4*n)*u*u-6*u+3)%p==0]
                if len(roots)!=2 or not all(all((2*(3-4*n+i)*u-6)%p for i in range(1,2*n-1))
                      and ((4*n-3)*u+3)%p for u in roots):
                    continue
                break
            for r in roots:
                w,e,g,rows=check(n,p,r)
                C,R,T=flint_rank(w,e,p,h)
                z,_=graded(w,e,p,h,False)
                assert z==0 and C==T
                print("direct vs. propagation",n,p,r,h,C,R,T,z)
