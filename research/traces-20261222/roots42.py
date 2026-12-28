"""Local necessary conditions in G1476, without a bound on A or on a pullback."""
from pathlib import Path
import sys
from math import gcd
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "heights-20261222"))
from limit41 import chains
from height41 import allow, terminal


def possible(B, path):
    d = g = B
    for ell, r, k, tail, ms in path:
        if g*ell % d:
            return False
        g = gcd(g, *ms)
        if not g*ell % d:
            return False
        W, rem = divmod(d*(r-k), ell)
        assert rem == 0
        for m in ms:
            if m*ell < d:
                continue
            j = m*(r-k)-W
            if j < 3 or not allow(m, j, r-k, 3, 2):
                return False
            if g == 1 and not terminal(m, j, r-k, 3, 2):
                return False
        d = tail
    return True


def table():
    rows = []
    for B in range(4, 10):
        x = chains(B)
        keep = [(a,t) for a,t in x if possible(B, t)]
        print("B",B,"all",len(x),"kept",len(keep))
        for a,t in keep:
            print(a,t)
            rows.append((B,a,t))
    return rows

if __name__ == "__main__":
    rows = table()
    assert rows == [(5,20,((4,5,1,1,t),)) for t in [(2,1,1),(2,2),(3,1)]] + [
        (7,21,((5,7,2,1,(2,1)),)),
        (7,35,((3,7,1,2,(5,)),)),
        (7,42,((6,7,1,1,(6,)),)),
        (8,28,((6,4,1,1,(7,)),)),
    ] + [(8,56,((7,8,1,1,(2,)*j+(1,)*(7-2*j)),)) for j in range(1,4)] + [
        (9,24,((6,3,1,1,(8,)),)),
        (9,36,((7,9,2,1,(4,)),)),
    ]

    single = []
    for t in (1,2,3):
        for s in (1,2,3):
            # t=1,2: N divides 29*s or 17*s. t=3: R <= 3.
            top = {1:(29*s+6)//5, 2:(17*s+6)//10, 3:3}[t]
            for R in range(2, top+1):
                B = R*t
                J = (B-1)*(R-1)-R
                N = 5*B-6
                if B < 4 or R*(B-1)-B < 8 or J <= B-1 or N//gcd(N,J) != s:
                    continue
                single.append((B,R*(B-1),R,t,J,s,s*J//N))
    assert single == [(7,42,7,1,29,1,1),(8,28,4,2,17,2,1),(9,24,3,3,13,3,1)]
    print("Single nonzero orbit, K=L=1:", single)
    print("All exact checks passed.")
