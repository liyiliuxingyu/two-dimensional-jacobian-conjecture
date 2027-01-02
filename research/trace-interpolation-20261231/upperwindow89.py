"""Finite boundary tests for the two disjoint ranges of the new argument."""
from math import gcd
from collections import Counter

tests=Counter()
max_shift=0
for g in range(1,201):
    qs=[q for q in range(1,g+1,2) if g%q==0]
    for a in range(1,32,2):
        d=g*a
        if d%5!=2:
            continue
        j=(4*d+2)//5
        t0=4*j-1
        for v in range(1,70):
            E=4*v+a
            if gcd(E,16*v)!=1:
                continue
            h=4*g*v
            s=g*E
            z=s-j
            M=16*d
            B=4*z+1
            assert B==4*s-t0 and h<=z
            for q in qs:
                if 2*q*E>=B:
                    continue
                if E<8*a:
                    if a==1:
                        tests["special"]+=1
                        assert v==1
                        continue
                    tests["low"]+=1
                    I=(B+2-E)//M
                    assert I<=1 and 2*q*E<M
                    if I==1:
                        tests["linear"]+=1
                        assert E>4*a
                        R={0,M%E}
                        if M%E==0:
                            assert B%E!=0 and (B+2)%E!=0
                        else:
                            assert B%E not in R or (B+2)%E not in R
                    continue
                assert E>8*a
                i=0
                w=2*q*E
                while w<=t0:
                    i+=1
                    w*=5
                max_shift=max(i,max_shift)
                m=4*g-2*q*5**i
                R=m*E
                tests["upper"]+=1
                assert R<B and 2*g<=m<4*g and m*a>2
                assert gcd(m,8*g)==2*q
                assert B>3*s and M<2*s
                assert 7*d*E<4*s*v and 7*d*E<2*M*v
                assert (m-g)*v>d and m*v<h
                if d%(2*v)==0:
                    tests["possible_no_departure"]+=1
                    assert g%2==0
                    assert B-R<M or R>=3*s
                    assert 16*((B-R+2-E)//M)<E
                if i:
                    tests["power"]+=1
                    assert g>=2 and w<=5*t0 and R>2*s and B-R<M
                if a==1:
                    assert v>=2 and g>=2
                    assert B-M>2*E
print("parameter counts (including q)",sorted(tests.items()))
print("largest power index",max_shift)
