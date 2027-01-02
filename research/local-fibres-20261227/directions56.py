"""Exact checks for G2976--G2999, with finite integer data only."""
from math import gcd, lcm
from collections import Counter, defaultdict
from itertools import product, combinations_with_replacement

def divs(n):
    return [d for d in range(1,n+1) if n%d==0]

def parts(lam, phi, beta, p):
    edges=[]
    graph=defaultdict(set)
    for i,h in enumerate(phi):
        for k in range(p*h):
            u,v=(-1,k%(p*lam)),(i,k%(p*beta[i]))
            graph[u].add(v)
            graph[v].add(u)
            edges.append((u,v))
    owner={}
    for orig in graph:
        if orig in owner:continue
        stack=[orig]
        while stack:
            vertex=stack.pop()
            if vertex in owner:continue
            owner[vertex]=orig
            stack.extend(graph[vertex])
    b=gcd(lam,*beta)
    assert len(set(owner.values()))==p*b
    h=Counter(owner[u] for u,v in edges)
    assert all(owner[u]==owner[v] for u,v in edges)
    nodes=Counter(owner.values())
    z=b-lam+sum(x-y for x,y in zip(phi,beta))
    assert z>=0 and z%b==0
    for o in nodes:
        assert h[o]-nodes[o]+1==z//b
    return z

def check_incidence():
    counts=Counter()
    totals=Counter()
    for lam in range(1,13):
        for m,n in combinations_with_replacement(range(1,5),2):
            phi=(lam*m,lam*n)
            for beta in product(*(divs(h) for h in phi)):
                b=gcd(lam,*beta)
                z=parts(lam,phi,beta,2)
                counts[z>0]+=1
                for bp in divs(lam):
                    ap=bp//gcd(bp,b)
                    loss=False
                    for h,bi in zip(phi,beta):
                        ai=bp//gcd(bp,bi)
                        assert ap%ai==0
                        # Fix the local part 0. Each compatible prefix occurs.
                        phases=Counter((k%bi,k%bp)for k in range(0,h,b))
                        assert len({u for u,v in phases})==bi//b
                        assert len({v for u,v in phases})==ap
                        assert all(c==h//lcm(bi,bp)for c in phases.values())
                        for v in {v for u,v in phases}:
                            assert sum(w==v for u,w in phases) == lcm(bi,bp)//lcm(b,bp)
                        # Positive directions at their individual lower bound.
                        # Use J=h, K=h/ai to test exact rounding and deficits.
                        assert h%ai==0 and (h//ai)%bi==0
                        residual=sum(h//ai//bi-phases[(k,0)] for k in range(0,bi,b))
                        assert b*residual==h//ai-h//ap
                        assert (residual==0)==(ap==ai)
                        loss|=residual>0
                    totals[loss]+=1
    print("incidence graphs (forest / positive Betti):",counts[False],counts[True])
    print("prefix match (all equal / strict loss):",totals[False],totals[True])

def check_orders():
    signs=Counter()
    for R in range(2,12):
        for K in range(1,R):
            if gcd(R,K)!=1:continue
            j=R-K
            for L,A in product(range(1,10),range(19)):
                W=R*L-K*A
                if W<=0 or L==A:continue
                for mu in combinations_with_replacement(range(1,7),2):
                    if W in [j*m for m in mu]:continue
                    B,Ac=L+K*sum(mu),A+R*sum(mu)
                    if Ac<=B:continue
                    J=(A-L,*(j*m-W for m in mu))
                    lam=gcd(B,Ac,*mu)
                    outer=gcd(B,Ac)
                    phi=(gcd(A,L),*(gcd(W,m) for m in mu))
                    assert sum(J)+2*W==Ac-B
                    assert all(h%lam==0 and v%h==0 for h,v in zip(phi,J))
                    assert all(gcd(u,v)==h for u,v,h in zip((L,*mu),J,phi))
                    g2=2*lam+2*W-outer-sum(phi)
                    assert g2>=0 and g2%(2*lam)==0
                    # Riemann-Hurwitz for xi on one completed first-face component.
                    r=(B-outer)+(L-phi[0])+sum(K*m-h for m,h in zip(mu,phi[1:]))
                    assert g2-2*lam==-2*B+r+2*W
                    signs[tuple(z>0 for z in J)]+=1
    print("signed slots (two sorted orbits):",sorted(signs.items()))

if __name__=="__main__":
    check_incidence()
    check_orders()
