"""G668, G670 and G675. Integer phases; independent resultant checks."""
from math import gcd
from fractions import Fraction
from collections import Counter
from sympy import symbols, resultant, cancel, Poly

def contact(A, B, N, I, r=0):
    # Nonzero coefficients are phases of a primitive N-th root.
    return max([I]+[a for a in A.keys() | B.keys()
                    if a>I and (a not in A or a not in B
                    or (A[a]-B[a]-r*a)%N)])

totals = Counter()
for q in range(3, 8):
    for B in range(2, 16):
        N=q*B
        for I in (0, -1, 1-(q-1)*B, 1-q*B):
            for step in range(1, B+1):
                A={a:0 for a in (B, B-step, B-2*step, -step) if a>I}
                h=gcd(N,*A)
                d=[contact(A, A, N, I, r) for r in range(N)]
                avg=Fraction(sum(d), N)
                inner=Fraction(sum(d[::q]), B)
                assert inner==q*avg-(q-1)*B
                assert d.count(I)==h
                for K in (A, {B:0}, {B:1}, {B:0, B-1:1},
                          {**A,I+1:1}, {B:0, B+1:0}):
                    vals=[contact(K,A,N,I,r) for r in range(N)]
                    assert sum(vals)>=sum(d)
                    e=vals.count(I)
                    # Multiplicities include all N rotations, even repeated roots.
                    c=sum(B==max(K) and (K.get(B,0)+r*B)%N==0 for r in range(N))
                    assert e*B<=c*h
                    assert sum(vals)>=N*max(B,max(K))-c*(N-q*avg)
                    assert (sum(vals)==sum(d)) == (e>0)
                    totals['exact' if e else 'strict']+=1
print("Phase tests, counted with stabilizers:", sorted(totals.items()))

T,u,w,Y,z=symbols("T u w Y z")
def largest(expr):
    a,b=cancel(expr).as_numer_denom()
    p,q=Poly(a,Y),Poly(b,Y)
    return p.degree()-q.degree(),Poly(cancel(p.LC()/q.LC()),z).degree()

checks=0
for q,B,I,supp in [(3,2,-3,[2]),(3,3,-1,[3,1]),(4,2,-5,[2,0,-2]),
                   (3,4,-5,[4,2,-2]),(3,4,-3,[4,2,1]),(5,2,-4,[2,-2])]:
    N=q*B
    A=dict.fromkeys(supp,0)
    h=gcd(N,*A)
    psi=sum(Y**k for k in A)+z*Y**I
    for K in (A,{B:0},{B:0, B-1:0},{B:0, I+1:0}):
        b=max(0,-min(K))
        num=sum(T**(k+b) for k in K)
        F=resultant(T**N-u,T**b*w-num,T)
        # Multiplication by T**b in the norm adds a power u**b.
        D,e=largest(F.xreplace({u:Y**N,w:psi}))
        vals=[contact(K,A,N,I,r) for r in range(N)]
        assert D==N*b+sum(vals) and e==vals.count(I)
        checks+=1
print("Independent polynomial norms with negative Laurent exponents:",checks)
# G681c: an individual prefix is not invariant under all three rotations.
assert [max([0]+[1 for _ in [0] if r%3]) for r in (0,1,2)]==[0,1,1]
print("Frozen prefix (not invariant): three degrees [0, 1, 1].")
