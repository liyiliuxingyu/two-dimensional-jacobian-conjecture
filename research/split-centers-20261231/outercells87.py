"""Finite edges in the outer row argument, independent integer arithmetic."""
from math import gcd
from collections import Counter

def candidates(H, limit):
    for z in range(1,limit+1):
        for j in range(2,(12*z+10)//5+1,2):
            s=j+z
            t=2*z+1-j//2
            if (2*t)%s == 0 or t%H or (4*s)%H:
                continue
            if not z*H < 2*s: continue
            yield j,z,s,t

# H=7 was reduced to z<20, H=8,9 to z<=3.
for H,cap in ((7,19),(8,3),(9,3)):
    assert not list(candidates(H,cap))
    print("order",H,"z <=",cap,": empty")
small=[]
for H in [3,4,6]:
    for j,z,s,t in candidates(H,15*H//4):
        if (2*s)%H or 2*s>2*z*H: continue
        l=t//H
        D=2*s//H-l
        if D>z: continue
        if l<=3:
            small.append((H,j,z,l,D))
        if H==6 and D<z: assert z>=17
assert small==[(4,10,8,3,6),(6,34,14,2,14),(6,46,20,3,19)]
print("H,j,z,l,D:",small)
# Complementary sanity check, not used to certify the unbounded step.
for H in [3,4,6]:
    counts=Counter()
    for j,z,s,t in candidates(H,240):
        if (2*s)%H or 2*s>2*z*H: continue
        l=t//H
        D=2*s//H-l
        g=gcd(s,2*t)
        counts['small' if D<z else 'edge' if D==z else 'large']+=1
        if D>=z: continue
        if H==3:
            assert 2*z<5*l and z>=g-1
        elif H==4:
            assert 6*g<=5*z+2 and 3*l>g
        else:
            if t%4==0 and s%2==1:
                assert 2*g<=3*l
            for a in range((z-D-2)//9+1):
                assert 4*(5*a+2)<3*l
    print("test z <= 240, order",H,dict(counts))
print("All checks concern necessary integer conditions only.")
