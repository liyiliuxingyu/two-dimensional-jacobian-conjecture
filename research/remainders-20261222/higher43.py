"""Extend the two comparisons from G1552 without tightening the input assumptions."""
from frontier43 import backward, small, strict
from fractions import Fraction as F
from math import gcd
from edges41 import next_nodes
from height41 import terminal, partitions


def compare(n, height):
    print("upper bound", n)
    for name,desc,asc in zip(("base","cubic"),backward(n,height),(small(n),strict(n))):
        asc = sorted(asc)
        assert asc == sorted(desc)
        print(name,"matched",len(asc))
        for row in asc:
            if row[0] >= 84:
                print(*row)


def nodes(m,J,width,p,q,g,cap=None):
    print("input",m,J,width,p,q,g,cap)
    assert not terminal(m,J,width,p,q)
    survivors = []
    for e,f,D,T in next_nodes(m,J,width):
        if e*g%m or e>=m*(p+q) or (cap and F(e,m)>cap):
            continue
        print("node",e,f,D,T)
        for k in range(1,m//f+1):
            z=m-f*k
            for ms in partitions(k,k):
                if not 2<=f*len(ms)+(z>0)<=e or any(r*e==m for r in ms+(z,)):
                    continue
                if gcd(g,*ms,z)!=1:  # beta has denominator two; a rational homogeneous power is forbidden
                    continue
                high=[(r,h*D,h*(r*D-T)) for h,r in [(1,z)]+[(f,r) for r in ms] if r*e>m]
                assert all(j.denominator == 1 for r,d,j in high)
                if all(terminal(r,int(j),d,p,q) for r,d,j in high):
                    print("survive",z,ms,"terminal",high)
                    survivors.append((z,ms))
    return survivors


if __name__ == "__main__":
    compare(89,72)
    assert nodes(10,14,2,11,2,2)==[(6,(1,))]
    assert nodes(10,16,3,3,2,2,F(1,2))==[]
    assert sorted(nodes(6,16,5,3,2,2,F(1,2)))==[(0,(5,1)),(1,(5,)),(5,(1,))]
