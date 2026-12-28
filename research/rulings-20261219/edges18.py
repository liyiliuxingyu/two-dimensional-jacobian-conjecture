"""Exact arithmetic for G250–258. No existence test for a Keller pair."""
from fractions import Fraction as Q
from math import gcd
from itertools import product
import sympy as sy

if not __debug__:
    raise RuntimeError("Run without -O")


def cost():
    B,C,S,D,k,t,Z,T,F,M,L = sy.symbols("B C S D k t Z T F M L")
    e1=(B-2*C)*Z-C*k-(S*C-1)*t
    e2=D*k-(S*B-1)*t-C*Z
    c=(B-2*C)*D-C*C
    E=S*(B-C)-1
    def zero(a):
        assert sy.expand(a)==0, a
    zero(C*e1+(B-2*C)*e2-(c*k-(B-C)*E*t))
    rep={Z:L*(D+T-F)-S*M,k:L*(B-T),t:M}
    j1=L*((B-2*C)*(D+T-F)-C*(B-T))-E*M
    j2=L*(D*(B-T-C)+C*(F-T))-E*M
    zero(e1.subs(rep)-j1)
    zero(e2.subs(rep)-j2)
    zero(C*j1+(B-2*C)*j2-(L*c*(B-T)-(B-C)*E*M))
    zero((B-2)*E-(B-2*C)*(S*(B-1)-1)-(C-1)*(S*B-2))
    n=0
    for B,C,S,D in product(range(3,25), range(1,13), range(5,15), range(1,31)):
        if B<=2*C or D*(B-2*C)<=C*C:
            continue
        a=Q(D*(B-2*C)-C*C,S*(B-C)-1)
        b=Q(D*(B-2)-1,S*(B-1)-1)
        assert 0<a<=b<Q(D,S)<Q(D*(B+D),S*(B+D)-1)
        n+=1
    print("G250 two eliminations, exact coefficient identities 5, inequality samples",n)


def reverse(bound):
    # Nodes storing the next slope, not just the coordinates.
    # The lower vertex of the last included edge need not be on an axis.
    nodes={D:set() for D in range(1,bound+1)}
    for D in range(1,bound+1):
        for L in range(1,D):
            for l in range(2,D):
                if l*L==D:
                    continue
                choices=nodes[L] if l*L>D else [(a0,Q(1)) for a0 in range(L)]
                for a0,nextd in sorted(choices):
                    t=Q((a0-L)*l,l*L-D)
                    K,R=t.denominator,t.numerator+t.denominator
                    if K>=R or Q(K,R)>=nextd or (l-1)%K or (D-L)%K:
                        continue
                    a=a0+R*((D-L)//K)
                    W=R*D-K*a
                    if W<R:
                        continue
                    assert (a-D)*(l*L-D)==(a0-L)*D*(l-1)
                    assert l*W==D*(R-K)
                    nodes[D].add((a,Q(K,R)))
                    mu=(D-L)//K
                    J=mu*(R-K)-W
                    yield D,a,L,a0,l,K,R,W,mu,J


def direct(bound,cap):
    # Independent forward equations scanning the leading X exponent.
    # The cap here is checked against the inverse list before use.
    possible={}
    for D in range(1,bound+1):
        for a in range(D+1,cap+1):
            for L in range(1,D):
                for a0 in range(a-(D-L)):
                    g=gcd(a-a0,D-L)
                    K,R=(D-L)//g,(a-a0)//g
                    W=R*D-K*a
                    if W<R or D*(R-K)%W:
                        continue
                    l=D*(R-K)//W
                    if not (1+K<=l<D) or (l-1)%K or l*L==D:
                        continue
                    if a0>L and not any(K*rr<R*kk for kk,rr in possible.get((L,a0),[])):
                        continue
                    possible.setdefault((D,a),[]).append((K,R))
                    yield D,a,L,a0,l,K,R,W,g,g*(R-K)-W


def edges():
    rows=set(reverse(14))
    cap=90
    a={r for r in rows if r[0]<=8}
    assert max(r[1] for r in a)<=cap
    assert a==set(direct(8,cap))
    print("G251 inverse and forward agree through D=8, candidate edges",len(a))
    print("D  #edges  max a  max J  #allowing J>=3 (necessary only)")
    for D in range(3,15):
        es=[r for r in rows if r[0]==D]
        print(D,len(es),max(r[1] for r in es),max(r[-1] for r in es),sum(r[-1]>=3 for r in es))
    exits=sorted(r for r in rows if r[0]<=5 and r[-1]>=3)
    assert exits==[(4,12,1,0,3,1,4,4,3,5),(5,20,1,0,4,1,5,5,4,11)]
    for D,a,L,a0,l,K,R,W,m,J in exits:
        assert gcd(D,l)==1
        print("G257–258 possible first edge", (a,D), (a0,L), "l K R W",l,K,R,W)
        assert not any(r[0]<=5 and r[2:4]==(D,a) for r in rows)
        for mu in range(2,m+1):
            j=mu*(R-K)-W
            if j>=3:
                assert gcd(mu,j)==1
                print("  initial multiplicity, J",mu,j)


def denominators():
    cases=0
    for m,J in product(range(2,16),range(1,40)):
        for l in range(2,m*J+2):
            T=Q(J,l-1)
            D=l*T/m
            f=D.denominator
            if f>m or (l-1)%f or l%m==0 or (f*T).denominator!=1:
                continue
            assert (l*J)%m==0 and J%((l-1)//f)==0 and gcd(m,J)>1
            cases+=1
    print("G256 internal splits passing divisibilities, finite check",cases)
    y=sy.Symbol("y")
    # Last-charge equality example for a finite segment of p=q+1.
    for q in range(2,30):
        A=y*(y**q+q+1)
        B=y**q+q
        assert sy.expand((q+1)*A*B.diff(y)-q*B*A.diff(y))==-q*q*(q+1)
    print("G253 elementary terminal Wronskians",28)


def families():
    # The derivation in the notes uses a prime divisor, valid without a cutoff.
    census={}
    for B,m in [(4,3),(5,2),(5,3),(5,4)]:
        J=(B-1)*m-B
        assert sy.isprime(J)
        for p in range(3,180):
            for q in range(2,p):
                if gcd(p,q)!=1:
                    continue
                S=p+q
                v=J//gcd(J,S*m-1)
                s=(S*m-1)//gcd(J,S*m-1)
                receives=p%s==0 or q%s==0
                if B==4:
                    expected=2*p==3*q-1
                elif m==2:
                    expected=p==2*q-1
                elif m==3:
                    expected=3*p==4*q+1 or p==6*q-2
                else:
                    expected=4*p==7*q+1 or 3*p==8*q-2
                assert receives==expected
                if not receives:
                    continue
                assert v==1 and s>1 and gcd(S,s)==1
                key=(B,m,"U" if p%s==0 else "V",max(p//s if p%s==0 else 0,q//s if q%s==0 else 0))
                census[key]=census.get(key,0)+1
                for a,b in [(p,q),(q,p)]:
                    short=int(b%s==0)
                    assert (a*m-short)%s==0
                    nlong=(a*m-short)//s
                    assert nlong*b+Q(short*b,s)==Q(p*q*m,s)
                    assert nlong*s+short==a*m
                beta=Q(B-m-1,m)+Q(s-1,m*s)
                assert beta==B-2-Q(S,s)
                assert (m+1)*(1+beta)>B
    print("G254, G257–258 (p<180) # by (B,m,divisible coordinate,quotient)")
    for k,v in sorted(census.items()):
        print(k,v)
    assert len(census)==6


if __name__=="__main__":
    cost()
    edges()
    denominators()
    families()
