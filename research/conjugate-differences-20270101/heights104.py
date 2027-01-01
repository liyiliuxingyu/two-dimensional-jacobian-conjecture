"""Exact abstract split profiles and discriminant sign tests, not polynomial realizations."""
from fractions import Fraction as Q
from math import gcd
from random import Random

rng = Random(6956)
counts = [0]*6


def run(u,v,B,D,w,a,depth):
    K = u+v+1
    S, n = K-1, u*B
    # v_i = (d-1 at split, height at split). Zero-height branches
    # stop at E=0, including coincident width and height zero.
    def leaves(M,W,E,path,depth):
        length = min(E/M, (S*E-W)/(S*M-1))
        assert length > 0
        if depth == 0 or M==1:
            h = E-M*length
            assert h>=0 and (h==0 or S*h==W-length)
            return [(M,h,W-length,path)]
        z = rng.randrange(1,5)
        t = length*Q(z,6)
        k = rng.randrange(1,M)
        return (leaves(k,W-t,E-M*t,path+[(W-t,0)],depth-1)
              + leaves(M-k,W-t,E-M*t,path+[(W-t,1)],depth-1))

    W = Q(w)
    E = W+1 if a==0 else W-(S-1)*a
    if S*E<=W:
        return
    core = leaves(B-D,W,E,[(W,0)],depth)
    fin = leaves(1,W,E,[(W,1)],0)
    assert fin[0][1]==a
    # The receiving D singletons are equidistant and carry the same height.
    roots = core+[(1,a,fin[0][2],[(W,i+1)]) for i in range(D)]
    m = [z[0] for z in roots]
    e = [z[1] for z in roots]
    assert sum(m)==B

    def split(i,j):
        return next(d for (d,b),(d1,c) in zip(roots[i][3],roots[j][3]) if b!=c)

    T = [max([e[i]]+[e[j]+roots[j][2]-split(i,j) for j in range(len(roots)) if i!=j])
         for i in range(len(roots))]
    for t in sorted(set(T+e)):
        q = sum(s for s,h in zip(m,e) if h>=t)
        x = sum(s for s,h in zip(m,T) if h>=t)
        assert x<=q or q>=K
        counts[0]+=1
    i = len(core)
    j = max(range(i),key=lambda j:e[j]+roots[j][2])
    H = Q(int(D*T[i]),D)
    counts[1]+=1
    if H<=a:
        return
    counts[2]+=1
    delta = e[j]-H
    assert delta>0 and D*H>=1
    assert (K-2)*(H-a)<=(B-D-K+1)*delta
    order = sorted((0 if b==j else split(j,b)-roots[j][2],b)
                   for b in range(len(roots)) for _ in range(m[b]))
    Q0 = order[:K]
    assert all(e[b]>=H for _,b in Q0)
    assert Q0[-1][0]<split(i,j)-roots[j][2]
    loss = sum(max(0,e[j]-e[b]) for _,b in Q0)
    profile = 0
    steps = sorted(set([d for d,b in Q0]))
    for l,r in zip(steps,steps[1:]):
        M = sum(d<=l for d,b in order)
        profile += (r-l)*(M-1)*(K-M)
    assert (K-2)*loss<=profile<=(K-1)**2*delta/4
    if loss:
        counts[3]+=1
    if B<=2*K:
        # Give each root the largest height up to H, preserving
        # a denominator D for the selected receivers.
        cuts = sorted(set([Q(0),H]+e))
        paid = 0
        saved = 0
        for l,r in zip(cuts,cuts[1:]):
            q = u*sum(s for s,h in zip(m,e) if h>=r)
            x = n if r<=H else q
            paid += (r-l)*(2*(n-1)*q-x*(2*n-x-1))
            if r>H:
                saved += (r-l)*q*(q-1)
        L = Q(11*u*K,15)
        assert saved>=L*(L-1)*delta
        assert paid>n-u
        counts[4]+=1
        if B==2*K:
            counts[5]+=1


for u in range(2,9):
    for v in range(2,9):
        if gcd(u,v)!=1:
            continue
        K = u+v+1
        for B in (K+1,K+3,2*K-1,2*K,2*K+3,3*K):
            for D in sorted(set([1, (B-K+1)//2, B-K])):
                for a in (Q(0),Q(1,5),Q(5,2)):
                    for depth in (0,1,2,3):
                        run(u,v,B,D,8*K*K,a,depth)
print("thresholds, trees, raised, positive loss, doubled, equality",*counts)
assert counts[3] and counts[5]
for k in range(6,201):
    l = k-6
    assert (4*(k-2)*11*k*(22*k-15)-225*(2*k-1)*(k+1)**2
            ==518*l**3+6053*l**2+18012*l+2277)
for n in range(2,121):
    for b in range(1,n):
        if gcd(n,b)!=1:
            continue
        # x=t^n, Z=t^b or t^(-b), so all root differences have one order.
        finite = n-1-n*(n-1)*Q(b,n)
        infinite = n-1+n*(n-1)*Q(b,n)
        assert finite+infinite==2*n-2 and finite<=0
print("Signs on monomial covers and exact rational inequalities passed.")
