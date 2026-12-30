"""Reverse the one-positive-child recurrence, then check the small degree cut.
No unexplained cut on the parent multiplicity. Mixed edges use the separately
proved inequalities. The small table is an overestimate of actual geometry.
"""
from math import gcd
from itertools import product

cap = 8


def pure(m,R):
    rows = []
    for s,f,g in product(range(1,cap+1),range(2,cap+1),range(1,cap+1)):
        if s*f*g > cap or R != ((s-1)*f+1)*g:
            continue
        j,rem = divmod(R+f*g,m)
        if rem or gcd(j,f)!=1:
            continue
        rows.append(((s,f,g,j),(f*m,s*f*g)))
    return sorted(rows, key=lambda p:p[1])


front = {(1,3),(2,3)}
done = set()
while front:
    m,R = min(front)
    front.remove((m,R))
    done.add((m,R))
    assert R==cap or m<=2
    edges = pure(m,R)
    print("pure parents of", m, R, edges)
    for data,pair in edges:
        assert R<pair[1]<=cap
        if pair not in done:
            front.add(pair)
assert done=={(1,3),(2,3),(2,4),(2,6),(4,8)}

# With m=2 and a negative sibling, j<W and W+R<=2*j force s=1.
cases = [(s,W,j,R) for s,W,j,R in product(range(1,9),repeat=4)
         if R>=3 and j<W and W+R<=2*j and R<s*W<=8]
assert cases and all(s==1 and 2*j>W for s,W,j,R in cases)
# The two remaining necessary equations have L=1 or m_1=1, respectively.
for s,W,j,R in cases:
    assert not (W-R==j and (2*j-W)%R==0)
    assert not (2*j==W+R and (W-j)%R==0)
print("Mixed edge exclusions checked.")

for n in range(10,19):
    q = n//2
    for p in ([n] if n%2 else [n-2,n-1]):
        if gcd(p,q)>1:
            continue
        A = (p-1)*(q-1)
        Q = 72*(A-2)-(n-1)*(6*(n-4)+2*(n-2)*(n-1)-2*(3*n-4))
        D = 36*(A-1)-6-(n-1)*(n-4)-(n-1)*(n-2)*(n-3)
        print("n p q Q62 D6",n,p,q,Q,D)
        assert (min(Q,D)>0) == ((n,p)!=(18,16))
