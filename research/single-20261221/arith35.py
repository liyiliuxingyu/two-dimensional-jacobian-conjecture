"""Two independent finite samples of the constraints G861-866 and G889-892."""
from collections import Counter
from math import gcd


def grid(max_B, max_S):
    direct, change = set(), set()
    for B in range(4, max_B + 1):
        k = B - 1
        for u in range(1, B):
            if B % u or B // u < 3:
                continue
            c = B // u
            J = (c-1)*k-c
            for S in range(5, max_S + 1):
                h = gcd(k*S-1, J)
                d, L = (k*S-1)//h, J//h
                for n in range(d, S-1, d):
                    m = S-n
                    if n < 2 or gcd(n, m) > 1 or (k*m-1) % d:
                        continue
                    direct.add((B,u,m,n,d,L))

            for A in range(1,c-1):
                C = c-1-A
                for L in range(1, C+1):
                    if C % L or (u*A*(A+1)-2*A-1) % L:
                        continue
                    assert gcd(k,L) == gcd(c,L) == 1
                    for r in range(max_S//k+1):
                        if gcd(r,L)>1:
                            continue
                        d = u*L+k*r
                        m = u*A-1+(k*A-c)*r//L
                        n = C*d//L
                        if m+n > max_S or min(m,n)<2 or gcd(m,n)>1:
                            continue
                        assert (k*(m+n)-1)*L == J*d
                        assert L+c*r == (c*d-L)//k
                        q = min(m,n)
                        if r:
                            if u==1:
                                assert 4*k*r < (q+1)**2
                            else:
                                assert q>=2*u-1 and 4*(k+1)*r < (q+u+1)**2
                        if q==2:
                            assert r==0
                            if u==1:
                                assert k==max(m,n)+3
                            elif u==2:
                                assert c>=4 and m==2*c-5 and n==2
                            else:
                                assert u==3 and c%2==1 and m==2 and n==3*c-6
                        change.add((B,u,m,n,d,L))
    assert direct == change
    return sorted(direct)


if __name__ == "__main__":
    sample = grid(96,350)
    print("both directions B<=96 S<=350, ordered targets:",len(sample))
    print("q=2 by u, before G884:", sorted(Counter(u for B,u,m,n,d,L in sample
                                                   if min(m,n)==2).items()))
    print("u=1, r>0. Sorted (B,p,L,r) for the indicated q, before G764")
    for q in range(2,9):
        options = [(B,max(m,n),L,(d-L)//(B-1)) for B,u,m,n,d,L in sample
                   if u==1 and d>L and min(m,n)==q]
        print(q,options)
    print("OK")
