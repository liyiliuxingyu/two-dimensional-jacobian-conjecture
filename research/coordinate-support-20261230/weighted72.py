"""Numerical consistency of G4375-G4383, without assuming any geometric realization."""
from fractions import Fraction as Q
from itertools import product
from math import floor, ceil
import sympy as s

def main():
    for count,(e,u,r,d,j) in enumerate(product(range(1,9), range(-6,7), range(1,8),
                                                range(1,10), range(1,7)),1):
        # m=1.  The independent integer j is l_B + 1.
        z=r+j-1
        a=d-floor(Q(u*d,r))
        other=Q((-z-e*u)*d,r)
        index=e*a-other
        assert index >= e*d+Q(z*d,r) >= (e+1)*d
        if other.denominator==1:
            assert index>=e*d+ceil(Q(z*d,r))
    print("Weighted lower bounds",count)
    n=0
    for a,b,c in product(range(-20,21),repeat=3):
        if a*a+b*c!=1:
            continue
        if not any(e*b==(a-1)*f and f*c==-(a+1)*e
                   for e in range(1,22) for f in range(1,22)):
            continue
        assert a*b>=0 and -a*c>=0
        n+=1
    print("Two-row integral reflections with selected weights",n)
    M=s.Matrix([[0,-1,1],[-1,0,-1],[0,0,-1]])
    e=s.ones(1,3)
    d=s.Matrix([3,5,2])
    assert M*M==s.eye(3) and e*M==-e
    assert list(M*d)==[-3,-5,-2] and M[0,2]==1
    print("Mixed row has negative weighted degree",list(M*d))
    t=s.symbols("t")
    for k in range(1,12):
        b=1/t
        theta=b.diff(t)/b**k
        assert s.cancel(theta+t**(k-2))==0
    print("Residue on the punctured line, exponents 1 through 11")
    w,c=s.symbols("w c")
    for k in range(1,9):
        p=t**k*w+c*t-1
        assert p.diff(w)==t**k
        assert s.cancel(p.subs({w:(1-c*t)/t**k}))==0
    print("Punctured equations, exponents 1 through 8")


if __name__=="__main__":
    main()
