"""G1436--1438. Enumerate the strict three-to-two case, total degree ≤42."""
from limit41 import chains, by_level, permitted

def candidates():
    for B in range(6,14):
        for b in range(1,B):
            if B%b:continue
            for A in range(B+9,43-B):
                if A*b%B:continue
                L=A*b//B-b
                if L<2 or (L==2 and b!=1):continue
                for m in range(max(12,B+2),2*B):
                    if m%b or m*(A+B)>42*B:continue
                    assert m*(A+B)%B==0
                    yield A,B,b,m,m*(A+B)//B

if __name__=='__main__':
    rows=list(candidates())
    print('A B b0 m total / levels / compatible')
    for A,B,b,m,n in rows:
        assert b>1
        options=[path for a,path in chains(B)
                 if a==A and path[0][0]%b==0 and by_level(B,m,path)]
        ok=[t for t in options if permitted(B,m,t)]
        print(A,B,b,m,n,'/',len(options),'/',len(ok))
        assert not ok
    assert len(rows)==6
